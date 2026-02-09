from django.db import models


class GuestPost(models.Model):
    title = models.CharField('제목', max_length=200)
    content = models.TextField('내용')
    author_name = models.CharField('작성자명', max_length=50, blank=True)
    password = models.CharField('비밀번호', max_length=128, blank=True)  # 수정/삭제 시 확인용
    created_at = models.DateTimeField('작성일', auto_now_add=True)
    updated_at = models.DateTimeField('수정일', auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = '비회원 게시글'
        verbose_name_plural = '비회원 게시글'

    def __str__(self):
        return self.title
