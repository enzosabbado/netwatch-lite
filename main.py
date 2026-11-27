
import json
import time
import logging
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from monitor import check_service
from telegram import send_telegram_message


BASE_DIR = Path(__file__).resolve().parent

CONFIG_FILE = BASE_DIR / "config" / "services.json"
LOG_DIR = BASE_DIR / "logs"
REPORT_FILE = LOG_DIR / "latest_report.json"

LOG_DIR.mkdir(exist_ok=True)

load_dotenv()


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(
            LOG_DIR / "netwatch.log",
            encoding="utf-8"
        )
    ]
)


def load_config():
    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        config = json.load(file)

    if not config.get("services"):
        raise ValueError(
            "Nenhum serviço foi configurado."
        )

    return config


def save_report(results):
    report = {
        "timestamp": datetime.now().isoformat(),
        "total_services": len(results),
        "online": sum(
            item["status"] == "ONLINE"
            for item in results
        ),
        "slow": sum(
            item["status"] == "SLOW"
            for item in results
        ),
        "offline": sum(
            item["status"] == "OFFLINE"
            for item in results
        ),
        "invalid_data": sum(
            item["status"] == "INVALID_DATA"
            for item in results
        ),
        "results": results
    }

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )


def format_report(results):
    lines = ["NETWATCH LITE - RELATORIO"]

    for item in results:
        lines.append("")
        lines.append(f"Servico: {item['name']}")
        lines.append(f"Status: {item['status']}")
        lines.append(f"HTTP: {item['status_code']}")
        lines.append(f"Latencia: {item['latency_ms']} ms")

        if item["summary"]:
            lines.append(f"JSON: {item['summary']}")

        if item["error"]:
            lines.append(f"Erro: {item['error']}")

    return "\n".join(lines)


def run_cycle(config, previous_states):
    logging.info("Iniciando verificacao dos servicos.")

    results = []

    for service in config["services"]:
        result = check_service(service, config)
        results.append(result)

        logging.info(
            "%s - %s - %s ms",
            result["name"],
            result["status"],
            result["latency_ms"]
        )

    save_report(results)

    changes = []

    for result in results:
        name = result["name"]
        current_status = result["status"]

        previous_status = previous_states.get(name)

        if previous_status != current_status:
            changes.append(result)

        previous_states[name] = current_status

    if changes:
        message = format_report(changes)

        try:
            send_telegram_message(message)
            logging.info("Notificacao enviada ao Telegram.")

        except Exception as exc:
            logging.error(
                "Falha ao enviar Telegram: %s",
                exc
            )

    else:
        logging.info("Nenhuma mudanca de estado.")

    logging.info("Relatorio salvo em %s", REPORT_FILE)


def main():
    config = load_config()

    interval = config["interval_seconds"]

    previous_states = {}

    logging.info("NetWatch Lite iniciado.")

    while True:
        try:
            run_cycle(config, previous_states)

        except Exception:
            logging.exception(
                "Erro inesperado no ciclo de monitoramento."
            )

        logging.info(
            "Proxima verificacao em %s segundos.",
            interval
        )

        time.sleep(interval)


if __name__ == "__main__":
    main()
