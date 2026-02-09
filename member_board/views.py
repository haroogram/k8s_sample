import os
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.conf import settings

from .models import MemberPost
from .forms import MemberPostForm


class MemberPostListView(LoginRequiredMixin, ListView):
    model = MemberPost
    login_url = '/accounts/login/'
    context_object_name = 'posts'
    template_name = 'member_board/list.html'
    paginate_by = 20

    def get_queryset(self):
        return super().get_queryset().select_related('author')


@login_required
def member_post_detail(request, pk):
    post = get_object_or_404(MemberPost, pk=pk)
    return render(request, 'member_board/detail.html', {'post': post})


@login_required
def member_post_create(request):
    if request.method == 'POST':
        form = MemberPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, '글이 등록되었습니다.')
            return redirect('member_board:detail', pk=post.pk)
    else:
        form = MemberPostForm()
    return render(request, 'member_board/form.html', {'form': form, 'title': '글쓰기'})


@login_required
def member_post_edit(request, pk):
    post = get_object_or_404(MemberPost, pk=pk)
    if post.author != request.user:
        messages.error(request, '수정 권한이 없습니다.')
        return redirect('member_board:list')
    if request.method == 'POST':
        form = MemberPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, '수정되었습니다.')
            return redirect('member_board:detail', pk=pk)
    else:
        form = MemberPostForm(instance=post)
    return render(request, 'member_board/form.html', {'form': form, 'post': post, 'title': '수정'})


@login_required
def member_post_delete(request, pk):
    post = get_object_or_404(MemberPost, pk=pk)
    if post.author != request.user:
        messages.error(request, '삭제 권한이 없습니다.')
        return redirect('member_board:list')
    if request.method == 'POST':
        post.delete()
        messages.success(request, '삭제되었습니다.')
        return redirect('member_board:list')
    return render(request, 'member_board/confirm_delete.html', {'post': post})


@login_required
@require_http_methods(['POST'])
def upload_view(request):
    """POST /upload: 회원 전용 파일 업로드, /data 하위 저장."""
    file = request.FILES.get('file') or request.FILES.get('upload')
    if not file:
        return JsonResponse({'error': '파일이 없습니다.'}, status=400)
    upload_dir = settings.MEDIA_ROOT
    os.makedirs(upload_dir, exist_ok=True)
    subdir = os.path.join(upload_dir, 'uploads')
    os.makedirs(subdir, exist_ok=True)
    path = os.path.join(subdir, file.name)
    with open(path, 'wb+') as dest:
        for chunk in file.chunks():
            dest.write(chunk)
    # MEDIA_URL 기준 상대 경로 반환
    relative = os.path.join('uploads', file.name).replace('\\', '/')
    return JsonResponse({'path': relative, 'name': file.name})
