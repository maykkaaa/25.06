from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class RoomFeature(models.Model):
    name = models.CharField(max_length=100, verbose_name="Room Name")
    def __str__(self):
        return self.name
    class Meta:
        verbose_name = "Особливі кімнати"# Create your models here.
        verbose_name_plural = "Особливості кімнат"


class Room(models.Model):
    ROOM_TYPE = [('conf', "Конферет зал"), ("Meet", "Кімната для зустрічей"), ("work", "Робоче місце")]
    title = models.CharField(max_length=100, verbose_name="Назва кімнати")
    room_type = models.CharField(max_length=4, choices=ROOM_TYPE, default="meet", verbose_name="Тип")
    capacity = models.PositiveIntegerField(verbose_name="Вмістимість осіб")
    price_per_hour = models.DecimaField(max_digits=8, decimal_places=2, verbose_naem="Ціна за годину")
    features = models.ManyToManyField(RoomFeature, blank = True, verbose_name = "Особливості")
    def __str__(self):
        return f"{self.get_room_type_display()}-{self.title} до {self.capacity} осіб"
    class Meta:
        verbose_name = "Кімната "# Create your models here.
        verbose_name_plural = "кімнати"

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Користувач")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, verbose_name="booking")
    custom_name = models.CharField(max_length=100, verbose_name='Ім.я замовника')
    custom_email = models.EmailField(verbose_name='почта замовника')
    start_time = models.DateTimeField(verbose_name = "дата і час початку" )
    end_time = models.DateTimeField(verbose_name = 'дата і час закінчення')
    is_confirmed = models.BooleanField(default=False, verbose_name = "підтверджено")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'Бронювання {self.id}: {self.room_title} користувачем {self.custom_name}'
    class Meta:
        verbose_name = 'бронювання'
        verbose_name_plural ="бронювання"