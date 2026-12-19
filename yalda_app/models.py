from django.db import models

class YaldaItem(models.Model):
    name = models.CharField(max_length=100)
    image_url = models.URLField() # یا models.ImageField اگر فایل آپلود می‌کنید
    content = models.TextField()
    # این خط را حتماً اضافه کنید:
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class HafezFal(models.Model):
    content = models.TextField()
    interpretation = models.TextField(blank=True, null=True)
    # این خط را حتماً اضافه کنید:
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"فال شماره {self.id}"
