import math

def calcular_velocidade_corte(diametro_peca_mm, rpm):
    """
    Realiza o calculo da velocidade de corte (Vc) em m/min durante a usinagem.

    Args:
        diametro_peca_mm (float): Diâmetro da peça em milímetros (mm).
        rpm (float): Número de rotações por minuto (RPM).

    Returns:
        float: Velocidade de corte (Vc) em metros por minuto (m/min).
               Retorna None se os valores de entrada forem inválidos.
    """
    # Validar se o diâmetro e o RPM são positivos.
    if diametro_peca_mm <= 0:
        print("Erro: O diâmetro da peça deve ser maior que zero.")
        return None
    if rpm <= 0:
        print("Erro: O número de rotações por minuto (RPM) não pode ser negativo ou menor que 0.")
        return None

    # Define o valor de pi. Usamos math.pi para ter uma precisão maior.
    # A questão menciona 3.14, mas usar math.pi é uma boa prática para precisão.
    pi = math.pi

    # Calcula a velocidade de corte usando a fórmula Vc = (π * D * N) / 1000
    vc = (pi * diametro_peca_mm * rpm) / 1000

    return vc


# --- Bloco principal do programa para interação com o usuário ---
if __name__ == "__main__":
    print("--- Calculadora de Velocidade de Corte (Vc) ---")

    try:
        # Solicita o diâmetro da peça ao usuário
        diametro = float(input("Digite o diâmetro da peça em milímetros (mm): "))

        # Solicita o número de rotações por minuto (RPM) ao usuário
        rotacoes_por_minuto = float(input("Digite o número de rotações por minuto (RPM): "))

        # Chama a função para calcular a velocidade de corte
        velocidade_corte = calcular_velocidade_corte(diametro, rotacoes_por_minuto)

        # Exibe o resultado se o cálculo foi bem-sucedido
        if velocidade_corte is not None:
            print(f"\n--- Resultado ---")
            # Formata o resultado para duas casas decimais
            print(f"A velocidade de corte (Vc) é: {velocidade_corte:.2f} m/min")

    except ValueError:
        # Captura e trata erros se o usuário digitar algo que não é um número
        print("\nErro: Por favor, digite valores numéricos válidos para o diâmetro e o RPM.")
    except Exception as e:
        # Captura e trata qualquer outro erro inesperado
        print(f"\nOcorreu um erro inesperado: {e}")
