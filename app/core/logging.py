import json
import logging
import sys

from app.core.config import settings


class JsonFormatter(logging.Formatter):
    def format(self, record):
        base = {
            'level': record.levelname,
            'msg': record.getMessage(),
            'logger': record.name,
        }
        if record.exc_info:
            base['exc_info'] = self.formatException(record.exc_info)

        return json.dumps(base, ensure_ascii=False)


def init_logging():
    handler = logging.StreamHandler(sys.stdout)
    if settings.log_json:
        formatter = JsonFormatter()
    else:
        formatter = logging.Formatter("%(levelname)s %(name)s: %(message)s")

    handler.setFormatter(formatter)

    root = logging.getLogger()
    root.setLevel(settings.log_level)
    root.handlers = [handler]
    root.propagate = False
