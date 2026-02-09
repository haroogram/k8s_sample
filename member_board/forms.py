from django import forms
from .models import MemberPost


class MemberPostForm(forms.ModelForm):
    class Meta:
        model = MemberPost
        fields = ('title', 'content', 'attachment')
