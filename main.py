import flet as ft
import flet_audio as fta

def main(page: ft.Page):
    page.title = "Minha Rádio"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Lista de rádios (você pode trocar os links depois)
    radios = {
        "Rádio Rock (Teste)": "https://radioparadise.com",
        "Rádio Pop/Mix (Teste)": "https://radioparadise.com",
    }

    status_texto = ft.Text("Selecione uma rádio e toque em Play", size=16)

    audio_player = fta.Audio(
        src=list(radios.values())[0],
        autoplay=False,
    )
    page.overlay.append(audio_player)

    def mudar_radio(e):
        nome = dropdown_radios.value
        audio_player.src = radios[nome]
        audio_player.play()
        status_texto.value = f"Tocando agora: {nome}"
        page.update()

    def tocar(e):
        audio_player.play()
        status_texto.value = f"Tocando agora: {dropdown_radios.value}"
        page.update()

    def pausar(e):
        audio_player.pause()
        status_texto.value = "Rádio pausada"
        page.update()

    dropdown_radios = ft.Dropdown(
        label="Escolha a Estação",
        width=280,
        value=list(radios.keys())[0],
        options=[ft.dropdown.Option(nome) for nome in radios.keys()],
        on_change=mudar_radio,
    )

    page.add(
        ft.Icon(ft.Icons.RADIO, size=80, color=ft.Colors.BLUE_400),
        ft.Text("Player de Rádio", size=26, weight="bold"),
        ft.Container(height=10),
        dropdown_radios,
        ft.Container(height=15),
        status_texto,
        ft.Container(height=20),
        ft.Row(
            [
                ft.ElevatedButton("Play", icon=ft.Icons.PLAY_ARROW, on_click=tocar),
                ft.ElevatedButton("Pausar", icon=ft.Icons.PAUSE, on_click=pausar),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
    )

ft.app(main)
