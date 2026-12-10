from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from blog.constants import N_POSTS_ON_MAIN
from blog.models import Category, Post


def index(request):
    post_list = Post.objects.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )[:N_POSTS_ON_MAIN]

    return render(
        request,
        'blog/index.html',
        {'post_list': post_list},
    )


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    post_list = Post.objects.filter(
        category=category,
        is_published=True,
        pub_date__lte=timezone.now(),
    )

    return render(
        request,
        'blog/category.html',
        {'category': category, 'post_list': post_list},
    )


def post_detail(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id,
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )

    return render(
        request,
        'blog/detail.html',
        {'post': post},
    )
