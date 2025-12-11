from django.db import models

# Tabla Clientes
class Cliente(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    correo = models.EmailField(max_length=100, verbose_name="Correo Electrónico")
    fecha_reg = models.DateField(verbose_name="Fecha de Registro")

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# Tabla Personal (Empleados) - SIN la clave foránea 'atraccion'
class Personal(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    puesto = models.CharField(max_length=100, verbose_name="Puesto")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    salario = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Salario")

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.puesto})"

# Tabla Juegos Mecánicos (Atracciones) - CON la clave foránea 'encargado'
class JuegoMecanico(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    tipo = models.CharField(max_length=50, verbose_name="Tipo")
    capacidad = models.IntegerField(verbose_name="Capacidad")
    estado = models.CharField(max_length=50, verbose_name="Estado")
    altura_min = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="Altura Mínima (m)")
    
    # Aquí SÍ se queda la relación (Clave Foránea)
    encargado = models.ForeignKey(Personal, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Empleado Encargado", related_name="juegos_supervisados")

    def __str__(self):
        return self.nombre

# Tabla Puestos de Comida
class PuestoComida(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    ubicacion = models.CharField(max_length=100, verbose_name="Ubicación")
    horario = models.CharField(max_length=100, verbose_name="Horario")
    tipo = models.CharField(max_length=100, verbose_name="Tipo (Tienda/Rest)")
    
    encargado = models.ForeignKey(Personal, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Empleado Encargado", related_name="puestos_a_cargo")

    def __str__(self):
        return self.nombre

# Tabla Boletos
class Boleto(models.Model):
    tipo = models.CharField(max_length=50, verbose_name="Tipo de Boleto")
    precio = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Precio")
    fecha_compra = models.DateField(verbose_name="Fecha de Compra")
    metodo_pago = models.CharField(max_length=50, verbose_name="Método de Pago")
    
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='boletos', verbose_name="Cliente")
    juego = models.ForeignKey(JuegoMecanico, on_delete=models.CASCADE, related_name='boletos_vendidos', verbose_name="Atracción/Juego")

    def __str__(self):
        return f"Boleto {self.tipo} - {self.cliente.nombre}"