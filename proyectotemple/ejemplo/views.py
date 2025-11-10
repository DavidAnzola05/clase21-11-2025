# Importar las funciones necesarias para trabajar con vistas y redirecciones
from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404  # Para manejar excepciones 404
from .models import Producto
from .serializers import ProductoSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# Vista para listar productos en HTML
def listar_productos(request):
    # Obtener todos los productos desde la base de datos
    productos = Producto.objects.all()
    
    # Renderizar la plantilla HTML 'listar_productos.html' y pasar los productos como contexto
    return render(request, 'ejemplo/listar_productos.html', {'prod': productos})

# Vista para agregar un producto (HTML)
def agregar_producto(request):
    # Verificar si el método de la solicitud es POST (es decir, si el formulario fue enviado)
    if request.method == 'POST':  
        # Obtener los datos del formulario
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion', '')
        
        try:
            cantidad = int(request.POST.get('cantidad'))
            precio = float(request.POST.get('precio'))
        except ValueError:
            # Manejar los errores si los valores no son numéricos
            return render(request, 'ejemplo/agregar_producto.html', {'error': 'Cantidad o precio no válidos'})
        
        # Crear un nuevo producto en la base de datos con los datos obtenidos del formulario
        Producto.objects.create(
            nombre=nombre, descripcion=descripcion, cantidad=cantidad, precio=precio
        )
        
        # Redirigir a la lista de productos después de agregar el nuevo producto
        return redirect('listar_productos')
    
    return render(request, 'ejemplo/agregar_producto.html')

# Vista para modificar un producto (HTML)
def modificar_producto(request, id_producto):
    # Buscar el producto que se quiere modificar por su ID
    producto = get_object_or_404(Producto, id=id_producto)
    
    # Si la solicitud es POST (es decir, el formulario fue enviado)
    if request.method == 'POST':
        # Actualizar los datos del producto con los valores obtenidos del formulario
        producto.nombre = request.POST.get('nombre', producto.nombre)
        producto.descripcion = request.POST.get('descripcion', producto.descripcion)
        
        try:
            producto.cantidad = int(request.POST.get('cantidad', producto.cantidad))
            producto.precio = float(request.POST.get('precio', producto.precio))
        except ValueError:
            # Manejar los errores si los valores no son numéricos
            return render(request, 'ejemplo/modificar_producto.html', {'producto': producto, 'error': 'Cantidad o precio no válidos'})
        
        # Guardar los cambios en la base de datos
        producto.save()
        
        # Redirigir al listado de productos después de modificar el producto
        return redirect('listar_productos')
    
    return render(request, 'ejemplo/modificar_producto.html', {'producto': producto})

# Vistas para la API (JSON)
def eliminar_producto(request, id_producto):
    # Buscar el producto a eliminar
    producto = get_object_or_404(Producto, id=id_producto)
    producto.delete()  # Eliminar el producto
    return redirect('listar_productos')  # Redirigir a la lista de productos


# Vista para listar todos los productos (API)
@api_view(['GET'])
def listar_productos_api(request):
    productos = Producto.objects.all()
    serializer = ProductoSerializer(productos, many=True)
    return Response({'productos': serializer.data})

# Vista para agregar un producto (API)
@api_view(['POST'])
def agregar_producto_api(request):
    serializer = ProductoSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response({'mensaje': 'Producto agregado', 'producto': serializer.data}, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Vista para modificar un producto (API)
@api_view(['PUT'])
def modificar_producto_api(request, id_producto):
    try:
        producto = Producto.objects.get(id=id_producto)
    except Producto.DoesNotExist:
        raise Http404("Producto no encontrado")

    serializer = ProductoSerializer(producto, data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response({'mensaje': 'Producto actualizado', 'producto': serializer.data})
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Vista para eliminar un producto (API)
@api_view(['DELETE'])
def eliminar_producto_api(request, id_producto):
    try:
        producto = Producto.objects.get(id=id_producto)
    except Producto.DoesNotExist:
        raise Http404("Producto no encontrado")
    
    producto.delete()
    return Response({'mensaje': 'Producto eliminado'}, status=status.HTTP_204_NO_CONTENT)
