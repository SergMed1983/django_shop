from django.core.management import call_command
from django.core.management.base import BaseCommand

from shop.models import Category, Product


class Command(BaseCommand):
    help = "Очищает базу и загружает данные из фикстуры shop_fixture.json"

    def handle(self, *args, **kwargs):
        # 1. Предварительное удаление данных (сначала продукты, потом
        # категории)
        self.stdout.write(self.style.WARNING("Удаляем старые данные..."))
        Product.objects.all().delete()
        Category.objects.all().delete()

        # 2. Загрузка данных из фикстуры
        self.stdout.write(self.style.SUCCESS("Загружаем новые данные из фикстуры..."))
        call_command("loaddata", "shop_fixture.json")

        self.stdout.write(self.style.SUCCESS("Данные успешно загружены!"))
