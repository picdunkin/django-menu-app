from django.db import models


class MenuItem(models.Model):
    menu = models.ForeignKey("menu.Menu", on_delete=models.CASCADE, null=False)
    name = models.CharField(max_length=500, null=False)
    url = models.CharField(max_length=500, null=False)
    parent = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name

class Menu(models.Model):
    name = models.CharField(max_length=50, unique=True, null=False)

    def __str__(self):
        return self.name