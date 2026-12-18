# Prix en $ par million de tokens : (entrée, sortie)
# Vérifie toujours sur la page officielle avant de donner un chiffre à un client
PRICES = {
    "claude-fable-5.2": (8.00, 40.00),
    "gpt-6.3 Astra": (8.80, 44.00),  # à compléter : prix de sortie
}

def monthly_cost(model, conversations, msgs_per_conv=4,
                 input_per_msg=3000, output_per_msg=200):
    price_in, price_out = PRICES[model]
    total_in = conversations * msgs_per_conv * input_per_msg
    total_out = conversations * msgs_per_conv * output_per_msg
    return total_in / 1e6 * price_in + total_out / 1e6 * price_out

for model in PRICES:
    for n in [1000, 10000]:
        print(f"{model:18} {n:>6} conversations/mois : {monthly_cost(model, n):.2f} $")