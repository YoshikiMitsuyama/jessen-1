
from django.db import models

# Create your models here.
from django.db import models


class Schedule(models.Model):
    title = models.CharField(max_length=100)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    location = models.CharField(max_length=255, blank=True, null=True)
    color = models.CharField(max_length=20, default='#0ABAB5')  # ティファニーブルー
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Schedule(models.Model):
    title = models.CharField(max_length=100)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    location = models.CharField(max_length=255, blank=True, null=True)
    color = models.CharField(max_length=20, default='#0ABAB5')
    is_completed = models.BooleanField(default=False)
    # 繰り返し予定をまとめて削除・編集するためのID
    group_id = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.title
