from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet

from .models import Article, Tag, Scope


class ScopeInlineFormSet(BaseInlineFormSet):
    def clean(self):
        main_count = 0
        has_any = False

        for form in self.forms:
            if form.cleaned_data and not form.cleaned_data.get('DELETE'):
                has_any = True
                if form.cleaned_data.get('is_main'):
                    main_count += 1

        if has_any and main_count == 0:
            raise ValidationError('Укажите основной раздел')
        if main_count > 1:
            raise ValidationError('Основным может быть только один раздел')


class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormSet
    verbose_name = 'Тематика Статьи'
    verbose_name_plural = 'Тематики Статьи'


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [ScopeInline]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    pass