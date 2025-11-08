from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['bike', 'start_time', 'end_time']
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        bike = cleaned_data.get('bike')
        start = cleaned_data.get('start_time')
        end = cleaned_data.get('end_time')

        if start and end and start >= end:
            raise forms.ValidationError("Время начала должно быть раньше времени окончания.")

        if bike and start and end:
            overlapping = Booking.objects.filter(
                bike=bike,
                end_time__gt=start,
                start_time__lt=end
            )
            if overlapping.exists():
                raise forms.ValidationError("Этот велосипед уже забронирован на выбранное время.")
