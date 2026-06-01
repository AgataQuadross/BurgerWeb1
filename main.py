# --- IMPORTANTE PRO COLAB ---
import ipywidgets as widgets
from IPython.display import display, HTML

# --- NOSSAS FUNÇÕES ---

def atualizar_preco(change=None):
    total = 0.0

    tabela_precos = [
        (var_australiano, 5.00), (var_gergelim, 5.00), (var_brioche, 5.00),
        (var_hamburguer, 20.00),
        (var_cheddar, 3.00), (var_prato, 3.00), (var_provolone, 3.00),
        (var_gorgonzola, 4.00), (var_mussarela, 3.00), (var_parmesao, 4.50),
        (var_bacon, 4.00), (var_cebola, 3.50), (var_alface, 2.50),
        (var_tomate, 2.50), (var_maionese, 2.00), (var_picles, 3.00), (var_ovo, 3.00)
    ]

    for var, valor in tabela_precos:
        if var.value:
            total += valor

    lbl_preco.value = f"<h3><b>Preço Total: R$ {total:.2f}</b></h3>".replace(".", ",")

def finalizar_pedido(b):
    lbl_alerta.value = ""

    total_paes = var_australiano.value + var_gergelim.value + var_brioche.value

    if total_paes == 0:
        lbl_alerta.value = "<div style='background-color: #ffcccc; color: red; padding: 10px; border: 1px solid red; border-radius: 5px; text-align: center; font-weight: bold;'>ALERTA DE ERRO: Você precisa escolher um tipo de pão!</div>"
        return

    if total_paes > 1:
        lbl_alerta.value = "<div style='background-color: #ffcccc; color: red; padding: 10px; border: 1px solid red; border-radius: 5px; text-align: center; font-weight: bold;'>ALERTA DE ERRO: Por favor, selecione apenas um tipo de pão.</div>"
        return

    lista_queijos = [
        var_cheddar, var_prato, var_provolone,
        var_gorgonzola, var_mussarela, var_parmesao
    ]
    total_queijos = sum(int(v.value) for v in lista_queijos)

    if total_queijos > 3:
        lbl_alerta.value = "<div style='background-color: #ffcccc; color: red; padding: 10px; border: 1px solid red; border-radius: 5px; text-align: center; font-weight: bold;'>LIMITE EXCEDIDO: O limite máximo é de 3 tipos de queijo por lanche.</div>"
        return

    # MENSAGEM DE SUCESSO
    lbl_alerta.value = "<div style='background-color: #d4edda; color: green; padding: 10px; border: 1px solid green; border-radius: 5px; text-align: center; font-weight: bold;'>Sucesso: Pedido finalizado! Já estamos preparando seu lanche.</div>"

    # --- RESETANDO OS INGREDIENTES APÓS O SUCESSO ---
    # Coloca tudo como False. O preço atualiza sozinho graças ao '.observe'
    var_australiano.value = False
    var_gergelim.value = False
    var_brioche.value = False

    # Queijos
    var_cheddar.value = False
    var_prato.value = False
    var_provolone.value = False
    var_gorgonzola.value = False
    var_mussarela.value = False
    var_parmesao.value = False

    # Adicionais e Molhos
    var_bacon.value = False
    var_cebola.value = False
    var_alface.value = False
    var_tomate.value = False
    var_maionese.value = False
    var_picles.value = False
    var_ovo.value = False
    # Obs: A carne (var_hamburguer) a gente nem mexe aqui, pra ela continuar marcada.

# --- CONFIGURAÇÃO DOS COMPONENTES ---

lbl_logo = widgets.HTML("<h2><b>[ LOGO BURGERWEB ]</b></h2>")
btn_login = widgets.Button(description="Login", layout=widgets.Layout(width='80px'))

frame_cabecalho = widgets.HBox([lbl_logo, btn_login], layout=widgets.Layout(justify_content='space-between', width='100%'))

texto_banner = "<div style='background-color: yellow; color: black; padding: 10px; font-weight: bold; text-align: center; border-radius: 5px; width: 100%;'>Atenção: Não estamos trabalhando com X-Ratão no momento<br>e não adicionamos mais do que 3 tipos de queijo.</div>"
lbl_banner = widgets.HTML(texto_banner)

# --- CHECKBOXES ---
var_australiano = widgets.Checkbox(description="Australiano (+ R$ 5,00)", value=False)
var_gergelim = widgets.Checkbox(description="Gergelim (+ R$ 5,00)", value=False)
var_brioche = widgets.Checkbox(description="Brioche (+ R$ 5,00)", value=False)

var_hamburguer = widgets.Checkbox(description="Hambúrguer de 160g (+ R$ 20,00) - Padrão", value=True, disabled=True)

var_cheddar = widgets.Checkbox(description="Cheddar (+ R$ 3,00)", value=False)
var_prato = widgets.Checkbox(description="Prato (+ R$ 3,00)", value=False)
var_provolone = widgets.Checkbox(description="Provolone (+ R$ 3,00)", value=False)
var_gorgonzola = widgets.Checkbox(description="Gorgonzola (+ R$ 4,00)", value=False)
var_mussarela = widgets.Checkbox(description="Mussarela (+ R$ 3,00)", value=False)
var_parmesao = widgets.Checkbox(description="Parmesão (+ R$ 4,50)", value=False)

var_bacon = widgets.Checkbox(description="Bacon (+ R$ 4,00)", value=False)
var_cebola = widgets.Checkbox(description="Cebola Caramelizada (+ R$ 3,50)", value=False)
var_alface = widgets.Checkbox(description="Alface (+ R$ 2,50)", value=False)
var_tomate = widgets.Checkbox(description="Tomate (+ R$ 2,50)", value=False)
var_maionese = widgets.Checkbox(description="Maionese Verde (+ R$ 2,00)", value=False)
var_picles = widgets.Checkbox(description="Picles (+ R$ 3,00)", value=False)
var_ovo = widgets.Checkbox(description="Ovo (+ R$ 3,00)", value=False)

# --- CONFIGURANDO OS MONITORES DE CLIQUE ---
todas_as_caixas = [
    var_australiano, var_gergelim, var_brioche, var_hamburguer, var_cheddar, var_prato,
    var_provolone, var_gorgonzola, var_mussarela, var_parmesao, var_bacon, var_cebola,
    var_alface, var_tomate, var_maionese, var_picles, var_ovo
]
for caixa in todas_as_caixas:
    caixa.observe(atualizar_preco, names='value')

# --- ORGANIZANDO AS SEÇÕES DA TELA ---
secao_paes = widgets.VBox([widgets.HTML("<h4><b>1. Escolha seu Pão (Obrigatório - Apenas 1):</b></h4>"), var_australiano, var_gergelim, var_brioche])
secao_carne = widgets.VBox([widgets.HTML("<h4><b>2. Carne:</b></h4>"), var_hamburguer])
secao_queijos = widgets.VBox([widgets.HTML("<h4><b>3. Queijos (Máximo 3):</b></h4>"), var_cheddar, var_prato, var_provolone, var_gorgonzola, var_mussarela, var_parmesao])
secao_adicionais = widgets.VBox([widgets.HTML("<h4><b>4. Adicionais e Saladas:</b></h4>"), var_bacon, var_cebola, var_alface, var_tomate, var_maionese, var_picles, var_ovo])

frame_centro = widgets.VBox([secao_paes, secao_carne, secao_queijos, secao_adicionais], layout=widgets.Layout(margin='10px 0px 10px 0px'))

# --- RODAPÉ E ALERTAS ---
lbl_alerta = widgets.HTML("")
lbl_preco = widgets.HTML("<h3><b>Preço Total: R$ 0,00</b></h3>")

btn_finalizar = widgets.Button(description="Finalizar Pedido", layout=widgets.Layout(width='160px'))
btn_finalizar.style.button_color = 'green'
btn_finalizar.on_click(finalizar_pedido)

frame_rodape = widgets.HBox([lbl_preco, btn_finalizar], layout=widgets.Layout(justify_content='space-between', width='100%'))

# --- MONTANDO O APP INTEIRO NA TELA ---
app_container = widgets.VBox(
    [frame_cabecalho, lbl_banner, frame_centro, lbl_alerta, frame_rodape],
    layout=widgets.Layout(width='600px', border='1px solid #ccc', padding='20px', background_color='#f9f9f9', border_radius='10px')
)

display(app_container)
atualizar_preco()
