from django.shortcuts import render

from articles.models import Article


def articles_list(request):
    template = 'articles/news.html'
    context = {}

    # используйте этот параметр для упорядочивания результатов
    # https://docs.djangoproject.com/en/3.1/ref/models/querysets/#django.db.models.query.QuerySet.order_by
    ordering = '-published_at'
    obj_articls = Article.objects.all().order_by(ordering).prefetch_related('scopes')
    context['object_list'] = obj_articls

    return render(request, template, context)
