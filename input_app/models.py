from django.db import models
from django.urls import reverse
from django.utils.timezone import now

# Create your models here.
class Tk(models.Model):
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=200, null=True, blank=True)

    def get_blocks_url(self):
        return reverse('block-list', kwargs={'pk': self.pk})

    def __str__(self):
        return f'{self.name}'


class Block(models.Model):
    key = models.PositiveIntegerField(verbose_name='number')
    tk = models.ForeignKey(Tk, on_delete=models.CASCADE)

    class Meta:
        unique_together = [["key", "tk"]]

    def get_valves_url(self):
        return reverse('valve-list', kwargs={'pk': self.tk.pk,
                                             'block': self.key})

    def __str__(self):
        return f'Тк: {self.tk} Блок: {self.key}'

    def save(self, *args, **kwargs):
        if self._state.adding is True:
            super(Block, self).save(*args, **kwargs)


class Valve(models.Model):
    key = models.PositiveIntegerField(verbose_name='valve')
    block = models.ForeignKey(Block, on_delete=models.CASCADE)

    class Meta:
        unique_together = [["key", "block"]]

    def get_records_url(self):
        return reverse('record-create', kwargs={'pk': self.block.tk.pk,
                                                'block': self.block.key,
                                                'valve': self.key})

    def __str__(self):
        return f'{self.block} Клапан: {self.key}'


class Record(models.Model):
    date = models.DateTimeField(default=now)
    ec = models.FloatField(default=0.0)
    ph = models.FloatField(default=0.0)
    valve = models.ForeignKey(Valve, on_delete=models.CASCADE)

    def get_absolute_url(self):
        return reverse('record-detail', kwargs={'pk': self.valve.block.tk.pk,
                                                'block': self.valve.block.pk,
                                                'valve': self.valve.pk,
                                                'record': self.pk})

    def __str__(self):
        return f'{self.pk}'

