TAG_METADATA = [
    {
        'name': 'User | v1',
        'description': 'Operation with user v1.',
    },
    {
        'name': 'healthz',
        'description': 'Standard health check.',
    },
]

TITLE = 'FastAPI Auth-Service'
DESCRIPTION = 'Implemented on FastAPI.\n\n'
VERSION = '0.0.1'

ERRORS_MAP = {
    'mongo': 'Mongo connection failed',
    'postgres': 'PostgreSQL connection failed',
    'redis': 'Redis connection failed',
    'rabbit': 'RabbitMQ connection failed',
}
