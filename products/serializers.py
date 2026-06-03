from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'sku', 'description', 'price', 'stock', 'category']
        
    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("El nombre debe tener al menos 3 caracteres.")
        return value

    def validate_description(self, value):
        palabras_prohibidas = ['falso', 'clon', 'ilegal', 'pirata']
        for palabra in palabras_prohibidas:
            if palabra in value.lower():
                raise serializers.ValidationError(f"La descripción contiene una palabra no permitida: '{palabra}'.")
        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("El precio debe ser un número mayor a 0.")
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("El stock no puede ser un número negativo.")
        return value

    def validate(self, data):
        name = data.get('name')
        category = data.get('category')
        
        if Product.objects.filter(name=name, category=category).exists():
            raise serializers.ValidationError({
                "non_field_errors": [f"Ya existe un producto llamado '{name}' en la categoría '{category}'."]
            })
            
        return data