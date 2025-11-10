# conversor/forms.py

from django import forms

class ConversionForm(forms.Form):
    
    # 1. El campo debe llamarse 'binary_input'
    binary_input = forms.CharField(
        label='Número Binario',
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Ej: 101101',
            'class': 'form-control' # (Esta clase ya no la usa el HTML nuevo, pero no importa)
        })
    )

    # 2. La función DEBE llamarse 'clean_binary_input'
    #    (clean_ + el nombre del campo)
    def clean_binary_input(self):
        
        # 3. Esta línea debe usar 'binary_input'
        data = self.cleaned_data['binary_input']

        if not data:
            raise forms.ValidationError("Este campo no puede estar vacío.")

        # 4. Esta es la lógica que revisa '0' y '1'
        if not all(c in '01' for c in data):
            # 5. Y este es el mensaje que deberías ver
            raise forms.ValidationError("¡Valor inválido! Solo se permiten '0' y '1'.")

        return data