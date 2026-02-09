from django.db import models
from django.conf import settings


class MemberPost(models.Model):
    title = models.CharField('제목', max_length=200)
    content = models.TextField('내용')
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='member_posts',
        verbose_name='작성자',
    )
    attachment = models.FileField('첨부파일', upload_to='uploads/%Y/%m/', blank=True, null=True)
    created_at = models.DateTimeField('작성일', auto_now_add=True)
    updated_at = models.DateTimeField('수정일', auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = '회원 게시글'
        verbose_name_plural = '회원 게시글'

    def __str__(self):
        return self.title
