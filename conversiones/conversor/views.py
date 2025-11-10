# conversor/views.py (CÓDIGO CORREGIDO)

from django.shortcuts import render
from .forms import ConversionForm  # 1. Importamos el formulario

def convertir_view(request):
    
    # 2. Inicializamos el formulario (vacío) y el contexto
    form = ConversionForm()
    contexto = {'form': form}

    # 3. Verificamos si el usuario está ENVIANDO datos
    if request.method == 'POST':
        
        # 4. Creamos una instancia del formulario CON los datos enviados
        form = ConversionForm(request.POST)
        
        # 5. --- ¡LA CORRECCIÓN CLAVE ESTÁ AQUÍ! ---
        #    Actualizamos el contexto INMEDIATAMENTE.
        #    Ahora 'contexto' tiene el formulario 'form'
        #    (que sabrá si es válido o no).
        contexto['form'] = form
        
        # 6. Ejecutamos la validación (aquí se llama a 'clean_binary_input')
        if form.is_valid():
            # 7. Si es válido, ¡a convertir!
            binary_input = form.cleaned_data['binary_input']
            
            try:
                decimal_val = int(binary_input, 2)
                octal_val = oct(decimal_val).replace("0o", "")
                hex_val = hex(decimal_val).replace("0x", "").upper()
                
                # 8. Añadimos los resultados al contexto
                contexto['decimal'] = decimal_val
                contexto['octal'] = octal_val
                contexto['hexadecimal'] = hex_val
                contexto['binary_input'] = binary_input
                
            except ValueError:
                form.add_error(None, "Error inesperado durante la conversión.")
    
    # 9. Renderizamos la plantilla con el 'contexto'.
    #    - Si fue GET, 'contexto' tiene el form vacío.
    #    - Si fue POST inválido, 'contexto' tiene el form CON los errores.
    #    - Si fue POST válido, 'contexto' tiene el form Y los resultados.
    return render(request, 'conversor/index.html', contexto)