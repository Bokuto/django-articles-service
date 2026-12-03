from django.shortcuts import render, redirect, get_object_or_404
from .models import Article
from .forms import ArticleForm

def article_list(request):
    posts = Article.objects.all().order_by('-pub_date')
    return render(request, 'articles/list.html', {'posts': posts})

def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = ArticleForm()
    return render(request, 'articles/form.html', {'form': form})

def article_edit(request, id):
    post = get_object_or_404(Article, id=id)
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = ArticleForm(instance=post)
    return render(request, 'articles/form.html', {'form': form})