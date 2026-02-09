from django import forms
from .models import GuestPost


class GuestPostForm(forms.ModelForm):
    class Meta:
        model = GuestPost
        fields = ('title', 'content', 'author_name', 'password')
        widgets = {
            'password': forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['author_name'].required = False
        self.fields['password'].required = False


class GuestPostAuthForm(forms.Form):
    """수정/삭제 시 비밀번호 확인"""
    password = forms.CharField(
        label='비밀번호',
        widget=forms.PasswordInput(attrs={'placeholder': '글 작성 시 입력한 비밀번호'}),
    )

    def __init__(self, *args, post=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.post = post

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if self.post and self.post.password and self.post.password != password:
            raise forms.ValidationError('비밀번호가 일치하지 않습니다.')
        return password
