import os
import json
import random
from django.shortcuts import render
from django.conf import settings
from django.http import JsonResponse
from .models import YaldaItem

def index(request):
    """
    نمایش صفحه اصلی سفره یلدا.
    آیتم‌های سفره (مثل میوه، شیرینی و...) را از دیتابیس می‌خواند.
    """
    items = YaldaItem.objects.all()
    return render(request, 'index.html', {'items': items})

def get_hafez_fal(request):
    """
    API برای دریافت فال تصادفی از فایل Faals.json.
    این تابع مستقیماً فایل JSON را می‌خواند و نیازی به دیتابیس برای فال ندارد.
    """
    # پیدا کردن مسیر دقیق فایل JSON در کنار manage.py
    json_path = os.path.join(settings.BASE_DIR, 'Faals.json')
    
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            faal_list = json.load(f)
        
        if not faal_list:
            return JsonResponse({'error': 'لیست فال‌ها در فایل JSON خالی است.'}, status=404)

        # انتخاب یک شعر تصادفی از لیست
        random_fal = random.choice(faal_list)

        # استخراج متن شعر و تفسیر (با پشتیبانی از کلیدهای مختلف برای اطمینان)
        content = random_fal.get('content', random_fal.get('poem', 'متنی یافت نشد'))
        interpretation = random_fal.get('interpretation', '')

        return JsonResponse({
            'title': 'فال حافظ شما',
            'content': f"{content}\n\nتفسیر: {interpretation}"
        })

    except FileNotFoundError:
        return JsonResponse({'error': f'فایل Faals.json در مسیر {json_path} پیدا نشد!'}, status=404)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'خطا در خواندن فایل JSON. فرمت فایل صحیح نیست.'}, status=500)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def get_item_detail(request, item_id):
    """
    API برای دریافت جزئیات یک آیتم از سفره (زمانی که روی هر آیتم کلیک می‌شود).
    این بخش از دیتابیس استفاده می‌کند.
    """
    try:
        item = YaldaItem.objects.get(id=item_id)
        return JsonResponse({
            'name': item.name,
            'content': item.content,
            'image_url': item.image_url
        })
    except YaldaItem.DoesNotExist:
        return JsonResponse({'error': 'آیتم پیدا نشد.'}, status=404)

# Create your views here.