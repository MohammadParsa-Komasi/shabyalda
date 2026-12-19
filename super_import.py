import os
import sys
import json
import django

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

PROJECT_NAME = 'core'
os.environ.setdefault("DJANGO_SETTINGS_MODULE", f'{PROJECT_NAME}.settings')

django.setup()

try:
    from yalda_app.models import HafezFal
except ImportError as e:
    sys.exit()

def run_import():
    file_path = os.path.join(BASE_DIR, 'Faals.json')

    if not os.path.exists(file_path):
        return
    with open(file_path, 'r', encoding='utf-8') as f:
        try:
            faals_data = json.load(f)
        except Exception as e:
            return
        
    count = 0
    for item in faals_data:
        poem_text = item.get('poem', '')
        interpretation_text = item.get('interpretation', '')

        if poem_text:
            HafezFal.objects.get_or_create(
                poem=poem_text,
                interpretation=interpretation_text
            )
            count += 1

if __name__ == '__main__':
    run_import()
