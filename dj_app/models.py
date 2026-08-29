from django.db import models


# Create your models here.
class Topic(models.Model):
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text


class Entry(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Meta 是英文单词 Metadata（元数据）的缩写。
        # 就是“关于数据的数据”。比如：这张表里的 text 是数据（内容），而表的名字、表里数据的排列方式、是否允许重复这些信息，就是“元数据”。
        # 当你在模型类里写一个 class Meta:，就等于告诉 Django：“我现在要开始设置关于这张表本身的属性了，而不是设置表里的具体字段。”
        verbose_name_plural = "entries"

    def __str__(self):
        if len(self.text) > 50:
            return f"{self.text[:50]}...."
        else:
            return self.text
