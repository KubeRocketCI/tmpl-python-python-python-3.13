# tmpl-python-python-3.13

KubeRocketCI template for a plain Python service on Python 3.13. The service is a small Flask app with one endpoint, `GET /api/hello`.

## Stack

| Component     | Version                                      |
| ------------- | -------------------------------------------- |
| Python        | 3.13 (`requires-python` in `pyproject.toml`) |
| Flask         | 3.1                                          |
| Tests         | pytest, through the Flask test client        |
| Lint          | flake8 and pylint, line length 120           |
| Runtime image | `python:3.13.13-alpine`                      |

Dependencies are pinned in `pyproject.toml`. `requirements.txt` repeats them for the Docker build, so change both together.

## Develop

```bash
pip install -r requirements.txt
python server.py                                  # http://localhost:8080/api/hello
python -m flake8 --max-line-length 120 .
python -m pylint server.py run_service.py tests
python -m pytest
```

`run_service.py` starts `server.py` in the background. It is kept for pipelines that start the service before running tests; the tests in this repo do not need it.

## Docker

```bash
docker build -t tmpl-python-3.13 .
docker run --rm -p 8080:8080 tmpl-python-3.13
```

## License

Apache License 2.0, see [LICENSE](LICENSE).
