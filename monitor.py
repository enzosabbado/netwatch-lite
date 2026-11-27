
import time
import requests


def check_service(service, config):
    """
    Verifica a disponibilidade de um serviço HTTP/HTTPS.
    Mede a latência e processa respostas JSON quando necessário.
    """

    url = service["url"]
    name = service["name"]

    timeout = config["timeout_seconds"]
    latency_threshold = config["latency_threshold_ms"]

    start_time = time.perf_counter()

    response = None
    status_code = None
    summary = ""
    error = None

    try:
        response = requests.get(
            url,
            timeout=timeout
        )

        status_code = response.status_code

        response.raise_for_status()

        # Processamento explícito de JSON
        if service.get("expect_json", False):
            data = response.json()

            if not isinstance(data, (dict, list)):
                raise ValueError(
                    "A resposta JSON não possui "
                    "estrutura válida."
                )

            json_field = service.get("json_field")

            if isinstance(data, dict) and json_field:
                summary = str(
                    data.get(json_field, "Campo não encontrado")
                )[:100]

            elif isinstance(data, list):
                summary = f"{len(data)} itens recebidos"

            else:
                summary = "JSON recebido e validado"

        latency_ms = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        if latency_ms > latency_threshold:
            status = "SLOW"
        else:
            status = "ONLINE"

    except requests.Timeout:
        latency_ms = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        status = "OFFLINE"
        error = "Timeout: o serviço demorou demais."

    except requests.HTTPError as exc:
        latency_ms = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        if exc.response is not None:
            status_code = exc.response.status_code

        status = "OFFLINE"
        error = f"Erro HTTP: {exc}"

    except requests.RequestException as exc:
        latency_ms = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        status = "OFFLINE"
        error = f"Falha de comunicação: {exc}"

    except ValueError as exc:
        latency_ms = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        status = "INVALID_DATA"
        error = f"Erro ao processar JSON: {exc}"

    result = {
        "name": name,
        "url": url,
        "status": status,
        "status_code": status_code,
        "latency_ms": latency_ms,
        "summary": summary,
        "error": error
    }

    return result
