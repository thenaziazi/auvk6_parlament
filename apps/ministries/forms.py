from django import forms

from apps.ministries.models import Ministries
from apps.tasks.models import Tasks
from apps.users.models import CustomUser


class MinisterTaskForm(forms.ModelForm):
    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        # Админ выбирает любое министерство, министр — только своё
        ministries = Ministries.objects.all()
        if not user.is_staff:
            ministries = ministries.filter(pk=user.ministry_id)
        self.fields["ministry"].queryset = ministries
        self.fields["ministry"].required = True
        self.fields["assigned_to"].queryset = CustomUser.objects.filter(ministry__in=ministries)
        self.fields["event"].required = True
        self.fields["assigned_to"].required = True

    def clean(self):
        cleaned_data = super().clean()
        ministry = cleaned_data.get("ministry")
        assigned_to = cleaned_data.get("assigned_to")
        if ministry and assigned_to and assigned_to.ministry_id != ministry.pk:
            self.add_error("assigned_to", "Ответственный должен состоять в выбранном министерстве.")
        return cleaned_data

    class Meta:
        model = Tasks
        fields = ["name", "description", "ministry", "assigned_to", "deadline", "event"]
