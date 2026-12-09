# Render start command:  gunicorn -c gunicorn.conf.py app:app
import os
bind = f"0.0.0.0:{os.environ.get('PORT', '10000')}"
workers = 1      # one process: the monitoring thread lives inside it
threads = 4
timeout = 120
