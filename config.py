import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')

INCIDENTS_FILE = os.path.join(DATA_DIR, 'incidents.json')
DATADOG_LOGS_FILE = os.path.join(DATA_DIR, 'datadog_logs.json')
KB_FILE = os.path.join(DATA_DIR, 'knowledge_base.json')
TEMPLATES_DIR = os.path.join(BASE_DIR, 'templates')

