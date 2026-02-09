from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView
from django.contrib import messages
from .models import GuestPost
from .forms import GuestPostForm, GuestPostAuthForm


class GuestPostListView(ListView):
    model = GuestPost
    context_object_name = 'posts'
    template_name = 'guest_board/list.html'
    paginate_by = 20


def guest_post_detail(request, pk):
    post = get_object_or_404(GuestPost, pk=pk)
    return render(request, 'guest_board/detail.html', {'post': post})


def guest_post_create(request):
    if request.method == 'POST':
        form = GuestPostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '글이 등록되었습니다.')
            return redirect('guest_board:list')
    else:
        form = GuestPostForm()
    return render(request, 'guest_board/form.html', {'form': form, 'title': '글쓰기'})


def guest_post_edit(request, pk):
    post = get_object_or_404(GuestPost, pk=pk)
    if request.method == 'POST':
        form = GuestPostForm(request.POST, instance=post)
        auth_form = GuestPostAuthForm(request.POST, post=post)
        if auth_form.is_valid() and form.is_valid():
            form.save()
            messages.success(request, '수정되었습니다.')
            return redirect('guest_board:detail', pk=pk)
        if not auth_form.is_valid():
            messages.error(request, '비밀번호가 일치하지 않습니다.')
    else:
        form = GuestPostForm(instance=post)
        auth_form = GuestPostAuthForm(post=post)
    return render(request, 'guest_board/form.html', {
        'form': form, 'auth_form': auth_form, 'post': post, 'title': '수정'
    })


def guest_post_delete(request, pk):
    post = get_object_or_404(GuestPost, pk=pk)
    if request.method == 'POST':
        auth_form = GuestPostAuthForm(request.POST, post=post)
        if auth_form.is_valid():
            post.delete()
            messages.success(request, '삭제되었습니다.')
            return redirect('guest_board:list')
        messages.error(request, '비밀번호가 일치하지 않습니다.')
        return redirect('guest_board:detail', pk=pk)
    return render(request, 'guest_board/confirm_delete.html', {'post': post, 'auth_form': GuestPostAuthForm(post=post)})
