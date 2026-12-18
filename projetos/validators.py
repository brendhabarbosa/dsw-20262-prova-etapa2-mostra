from django.core.exceptions import ValidationError

def validar_minimo_palavras(value):
    if len(value).strip() < 20:
        raise ValidationError(f"O resumo deve ter no mínimo 20 palavras")

def validar_tamanho_arquivo(value):
    limite_mb = 10 
    if value > limite_mb * 1024 * 1024:
        raise ValidationError("O tamanho do arquivo não deve ser superior a 10MB.")