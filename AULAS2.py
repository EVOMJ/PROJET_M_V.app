import flet as ft
import datetime


def main(page: ft.Page):
    # ---------- Configurações da Janela ----------
    page.title = "Fábrica do Programador"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 400
    page.window.height = 700
    page.window.min_width = 360
    page.window.max_width = 500
    page.window.min_height = 600
    page.window.max_height = 800
    page.window.center()
    page.padding = 0

    # ---------- Cores e Tema ----------
    primary_color = ft.Colors.CYAN_400
    secondary_color = ft.Colors.PURPLE_400
    background_color = ft.Colors.GREY_900
    card_color = ft.Colors.GREY_800

    # ---------- Estados e Dados ----------
    user_progress = {
        "mod1": {"progress": 100, "completed": True, "score": 95},
        "mod2": {"progress": 90, "completed": False, "score": 87},
        "mod3": {"progress": 65, "completed": False, "score": 72}
    }

    notifications = [
        {"title": "Novo conteúdo disponível", "message": "Módulo 3 atualizado", "read": False},
        {"title": "Desafio semanal", "message": "Complete 5 exercícios até sexta", "read": True},
        {"title": "Parabéns!", "message": "Você atingiu 85% de progresso", "read": True}
    ]

    # ---------- Funções de Animações ----------
    def create_scale_Animation(scale_value=0.95):
        return ft.ContainerScale(duration=100, scale=scale_value)

    def create_click_effect(container, scale=0.95):
        def animate_click(e):
            container.scale = create_scale_Animation(scale)
            container.update()
            page.update()
            
            # Reverter animação após um tempo
            import threading
            def revert_Animation():
                import time
                time.sleep(0.1)
                container.scale = create_scale_Animation(1.0)
                container.update()
                page.update()
            
            threading.Thread(target=revert_Animation, daemon=True).start()
        
        return animate_click

    # ---------- Componentes Reutilizáveis ----------
    def create_animated_button(text, icon=None, on_click=None, bgcolor=primary_color, color=ft.Colors.WHITE):
        container = ft.Container(
            content=ft.Row(
                [
                    ft.Icon(icon, color=color) if icon else ft.Container(width=0),
                    ft.Text(text, color=color, weight=ft.FontWeight.BOLD),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=10 if icon else 0,
            ),
            padding=15,
            border_radius=10,
            bgcolor=bgcolor,
            animate_scale=ft.Animation(100, "easeOut"),
        )
        
        if on_click:
            container.on_click = lambda e: [create_click_effect(container)(e), on_click(e)]
        
        return container

    def create_animated_card(title, subtitle, icon, route=None, on_click_extra=None):
        container = ft.Container(
            content=ft.Row(
                [
                    ft.Icon(icon, color=primary_color, size=28),
                    ft.Column(
                        [
                            ft.Text(title, weight=ft.FontWeight.BOLD, size=16),
                            ft.Text(subtitle, size=12, color=ft.Colors.GREY_400),
                        ],
                        expand=True,
                        spacing=2,
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, color=ft.Colors.GREY_500),
                ],
                alignment=ft.MainAxisAlignment.START,
            ),
            padding=15,
            border_radius=10,
            bgcolor=card_color,
            animate_scale=ft.Animation(100, "easeOut"),
        )
        
        def handle_click(e):
            create_click_effect(container, 0.98)(e)
            if route:
                change_page(route)
            if on_click_extra:
                on_click_extra(e)
        
        container.on_click = handle_click
        
        return ft.Card(
            elevation=3,
            content=container,
            margin=ft.margin.only(bottom=10),
        )

    def create_section_header(title):
        return ft.Container(
            content=ft.Row(
                [
                    ft.Text(title, size=18, weight=ft.FontWeight.BOLD, color=primary_color),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            margin=ft.margin.only(top=20, bottom=10),
        )

    # ---------- Páginas Funcionais ----------
    def home_page():
        return ft.Column(
            [
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Icon(ft.Icons.CODE, size=60, color=primary_color),
                            ft.Text("Fábrica do Programador", 
                                   size=24, weight=ft.FontWeight.BOLD,
                                   text_align=ft.TextAlign.CENTER),
                            ft.Text("Desenvolvendo habilidades, construindo o futuro", 
                                   size=14, color=ft.Colors.GREY_400,
                                   text_align=ft.TextAlign.CENTER),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                    ),
                    padding=20,
                    margin=ft.margin.only(bottom=20),
                ),
                
                create_section_header("Módulos de Aprendizado"),
                create_animated_card("Módulo 1: Introdução ao Python", 
                           "Fundamentos da linguagem Python", ft.Icons.PLAY_ARROW, "MOD1"),
                create_animated_card("Módulo 2: Estruturas de Controle", 
                           "Condicionais e loops", ft.Icons.CODE, "MOD2"),
                create_animated_card("Módulo 3: Projetos Práticos", 
                           "Aplicação dos conceitos", ft.Icons.BUILD, "MOD3"),
                
                create_section_header("Ações Rápidas"),
                ft.Row(
                    [
                        create_animated_button("Exercícios", ft.Icons.QUIZ, 
                                            lambda e: change_page("EXERCICIOS"),
                                            bgcolor=secondary_color),
                        create_animated_button("Desafios", ft.Icons.EMOJI_EVENTS,
                                            lambda e: show_snackbar("🏆 Novos desafios em breve!"),
                                            bgcolor=ft.Colors.ORANGE_400),
                    ],
                    spacing=10,
                ),
                
                create_section_header("Estatísticas Rápidas"),
                ft.Card(
                    content=ft.Container(
                        content=ft.Row(
                            [
                                ft.Column(
                                    [
                                        ft.Text("85%", size=24, weight=ft.FontWeight.BOLD,
                                               color=primary_color),
                                        ft.Text("Progresso", size=12, color=ft.Colors.GREY_400),
                                    ],
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                ),
                                ft.VerticalDivider(width=20),
                                ft.Column(
                                    [
                                        ft.Text("12", size=24, weight=ft.FontWeight.BOLD,
                                               color=secondary_color),
                                        ft.Text("Concluídos", size=12, color=ft.Colors.GREY_400),
                                    ],
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                ),
                                ft.VerticalDivider(width=20),
                                ft.Column(
                                    [
                                        ft.Text("3", size=24, weight=ft.FontWeight.BOLD,
                                               color=ft.Colors.ORANGE_400),
                                        ft.Text("Pendentes", size=12, color=ft.Colors.GREY_400),
                                    ],
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                        ),
                        padding=20,
                    ),
                    color=card_color,
                    margin=ft.margin.only(bottom=20),
                ),
            ],
            scroll=ft.ScrollMode.AUTO,
        )

    def desempenho_page():
        return ft.Column(
            [
                ft.Container(
                    content=ft.Text("📊 Desempenho", size=24, weight=ft.FontWeight.BOLD),
                    margin=ft.margin.only(bottom=20),
                ),
                
                ft.Card(
                    content=ft.Container(
                        content=ft.Column(
                            [
                                ft.Text("Progresso Geral", size=18, weight=ft.FontWeight.BOLD),
                                ft.Container(
                                    content=ft.ProgressBar(
                                        value=0.85,
                                        color=primary_color,
                                        bgcolor=ft.Colors.GREY_700,
                                    ),
                                    height=10,
                                    border_radius=5,
                                    margin=ft.margin.only(top=10, bottom=5),
                                ),
                                ft.Text("85% completo", size=12, color=ft.Colors.GREY_400),
                            ]
                        ),
                        padding=20,
                    ),
                    color=card_color,
                    margin=ft.margin.only(bottom=15),
                ),
                
                create_section_header("Módulos Concluídos"),
                create_animated_card("Módulo 1: Introdução", "100% concluído - Nota: 95", 
                                   ft.Icons.CHECK_CIRCLE, "MOD1"),
                create_animated_card("Módulo 2: Estruturas", "90% concluído - Nota: 87", 
                                   ft.Icons.CHECK_CIRCLE, "MOD2"),
                create_animated_card("Módulo 3: Projetos", "65% concluído - Nota: 72", 
                                   ft.Icons.PENDING, "MOD3"),
                
                ft.Row(
                    [
                        create_animated_button("Exportar Dados", ft.Icons.DOWNLOAD,
                                            lambda e: show_snackbar("📊 Dados exportados com sucesso!")),
                        create_animated_button("Compartilhar", ft.Icons.SHARE,
                                            lambda e: show_snackbar("🔗 Link de compartilhamento copiado!")),
                    ],
                    spacing=10,
                ),
            ],
            scroll=ft.ScrollMode.AUTO,
        )

    def notificacoes_page():
        unread_count = sum(1 for n in notifications if not n["read"])
        
        return ft.Column(
            [
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Text("🔔 Notificações", size=24, weight=ft.FontWeight.BOLD),
                            ft.Container(
                                content=ft.Text(str(unread_count), color=ft.Colors.WHITE, size=12),
                                bgcolor=ft.Colors.RED_400 if unread_count > 0 else ft.Colors.GREY_600,
                                padding=ft.padding.symmetric(horizontal=8, vertical=2),
                                border_radius=10,
                            ) if unread_count > 0 else ft.Container()
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    margin=ft.margin.only(bottom=20),
                ),
                
                *[
                    create_animated_card(
                        n["title"], 
                        n["message"], 
                        ft.Icons.NOTIFICATIONS_ACTIVE if not n["read"] else ft.Icons.NOTIFICATIONS,
                        on_click_extra=lambda e, n=n: mark_notification_read(n)
                    ) for n in notifications
                ],
                
                ft.Row(
                    [
                        create_animated_button("Marcar Todas como Lidas", ft.Icons.MARK_AS_UNREAD,
                                            lambda e: mark_all_read()),
                        create_animated_button("Limpar Todas", ft.Icons.DELETE,
                                            lambda e: clear_notifications()),
                    ],
                    spacing=10,
                ),
            ],
            scroll=ft.ScrollMode.AUTO,
        )

    def modulo_page(num, titulo, descricao):
        mod_key = f"mod{num}"
        progress = user_progress[mod_key]["progress"]
        score = user_progress[mod_key]["score"]
        
        return ft.Column(
            [
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(f"Módulo {num}", size=16, color=primary_color),
                            ft.Text(titulo, size=22, weight=ft.FontWeight.BOLD),
                        ]
                    ),
                    margin=ft.margin.only(bottom=20),
                ),
                
                ft.Card(
                    content=ft.Container(
                        content=ft.Column(
                            [
                                ft.Text("Descrição", size=18, weight=ft.FontWeight.BOLD,
                                       color=primary_color),
                                ft.Text(descricao, size=14, color=ft.Colors.GREY_300),
                            ]
                        ),
                        padding=20,
                    ),
                    color=card_color,
                    margin=ft.margin.only(bottom=20),
                ),
                
                ft.Card(
                    content=ft.Container(
                        content=ft.Column(
                            [
                                ft.Text("Progresso do Módulo", size=16, weight=ft.FontWeight.BOLD),
                                ft.Row(
                                    [
                                        ft.Text(f"{progress}%", size=14, color=primary_color),
                                        ft.Text("concluído", size=14, color=ft.Colors.GREY_400),
                                        ft.Text(f"Nota: {score}", size=14, color=secondary_color),
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                ),
                                ft.Container(
                                    content=ft.ProgressBar(
                                        value=progress/100,
                                        color=primary_color,
                                        bgcolor=ft.Colors.GREY_700,
                                    ),
                                    height=8,
                                    border_radius=4,
                                    margin=ft.margin.only(top=10),
                                ),
                            ]
                        ),
                        padding=20,
                    ),
                    color=card_color,
                    margin=ft.margin.only(bottom=20),
                ),
                
                create_section_header("Ações do Módulo"),
                ft.Row(
                    [
                        create_animated_button("Iniciar Aula", ft.Icons.PLAY_ARROW,
                                            lambda e: start_lesson(num)),
                        create_animated_button("Exercícios", ft.Icons.QUIZ,
                                            lambda e: start_exercises(num)),
                    ],
                    spacing=10,
                ),
                
                ft.Row(
                    [
                        create_animated_button("Simulado", ft.Icons.ASSESSMENT,
                                            lambda e: start_simulator(num)),
                        create_animated_button("Materiais", ft.Icons.BOOK,
                                            lambda e: show_materials(num)),
                    ],
                    spacing=10,
                ),
                
                ft.Container(height=20),
                
                create_animated_button("⬅ Voltar para Desempenho", ft.Icons.ARROW_BACK,
                                    lambda e: change_page("DESEMPENHO"),
                                    bgcolor=ft.Colors.GREY_700),
            ],
            scroll=ft.ScrollMode.AUTO,
        )

    # ---------- Funções dos Botões ----------
    def show_snackbar(message):
        page.show_snackbar(ft.SnackBar(content=ft.Text(message), duration=2000))

    def mark_notification_read(notification):
        notification["read"] = True
        show_snackbar("✅ Notificação marcada como lida")
        change_page("NOTIFICAÇÕES")

    def mark_all_read():
        for n in notifications:
            n["read"] = True
        show_snackbar("📭 Todas as notificações marcadas como lidas")
        change_page("NOTIFICAÇÕES")

    def clear_notifications():
        notifications.clear()
        show_snackbar("🗑️ Todas as notificações removidas")
        change_page("NOTIFICAÇÕES")

    def start_lesson(module_num):
        show_snackbar(f"🎬 Iniciando aula do Módulo {module_num}...")

    def start_exercises(module_num):
        show_snackbar(f"💪 Abrindo exercícios do Módulo {module_num}...")

    def start_simulator(module_num):
        show_snackbar(f"🎯 Iniciando simulado do Módulo {module_num}...")

    def show_materials(module_num):
        show_snackbar(f"📚 Mostrando materiais do Módulo {module_num}...")

    # ---------- Função de navegação ----------
    def change_page(route: str):
        page.views.clear()
        
        if route == "INICIO":
            content = home_page()
        elif route == "DESEMPENHO":
            content = desempenho_page()
        elif route == "NOTIFICAÇÕES":
            content = notificacoes_page()
        elif route == "EXERCICIOS":
            content = ft.Column(
                [
                    ft.Text("📝 Exercícios", size=24, weight=ft.FontWeight.BOLD),
                    ft.Text("Página de exercícios em desenvolvimento...", size=16),
                    create_animated_button("Voltar", ft.Icons.ARROW_BACK,
                                        lambda e: change_page("INICIO"))
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        elif route == "MOD1":
            content = modulo_page(1, "Introdução ao Python", 
                                "Aprenda os fundamentos da programação Python: variáveis, tipos de dados, operadores e sintaxe básica.")
        elif route == "MOD2":
            content = modulo_page(2, "Estruturas de Controle", 
                                "Domine condicionais (if/else), loops (while/for) e lógica de programação.")
        elif route == "MOD3":
            content = modulo_page(3, "Projetos Práticos", 
                                "Desenvolva projetos reais aplicando os conceitos aprendidos.")
        else:
            content = ft.Column(
                [
                    ft.Icon(ft.Icons.CONSTRUCTION, size=60, color=ft.Colors.ORANGE_400),
                    ft.Text("Em Desenvolvimento", size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(f"A página {route} está em construção...", 
                           size=14, color=ft.Colors.GREY_400),
                    create_animated_button("Voltar ao Início", ft.Icons.HOME,
                                        lambda e: change_page("INICIO"))
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                height=400,
            )
        
        page.views.append(ft.View(route, [content]))
        page.update()

    # ---------- Drawer (menu lateral) ----------
    drawer = ft.NavigationDrawer(
        bgcolor=card_color,
        indicator_color=primary_color,
        controls=[
            ft.Container(
                content=ft.Column(
                    [
                        ft.Icon(ft.Icons.CODE, size=40, color=primary_color),
                        ft.Text("Fábrica do Programador", 
                               size=16, weight=ft.FontWeight.BOLD),
                        ft.Text("v1.0.0", size=10, color=ft.Colors.GREY_500),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=5,
                ),
                padding=20,
                margin=ft.margin.only(bottom=10),
            ),
            ft.Divider(height=20),
            ft.NavigationDrawerDestination(
                label="INICIO", 
                icon=ft.Icons.HOME_ROUNDED,
                selected_icon=ft.Icons.HOME
            ),
            ft.NavigationDrawerDestination(
                label="DESEMPENHO", 
                icon=ft.Icons.BAR_CHART_OUTLINED,
                selected_icon=ft.Icons.BAR_CHART
            ),
            ft.NavigationDrawerDestination(
                label="NOTIFICAÇÕES", 
                icon=ft.Icons.NOTIFICATIONS_OUTLINED,
                selected_icon=ft.Icons.NOTIFICATIONS_ACTIVE
            ),
            ft.Divider(height=20),
            ft.NavigationDrawerDestination(
                label="AMIGOS", 
                icon=ft.Icons.PEOPLE_OUTLINE,
                selected_icon=ft.Icons.PEOPLE
            ),
            ft.NavigationDrawerDestination(
                label="SUPORTE", 
                icon=ft.Icons.LIVE_HELP_OUTLINED,
                selected_icon=ft.Icons.LIVE_HELP
            ),
            ft.NavigationDrawerDestination(
                label="CONFIGURAÇÕES", 
                icon=ft.Icons.SETTINGS_OUTLINED,
                selected_icon=ft.Icons.SETTINGS
            ),
            ft.Divider(height=20),
            ft.NavigationDrawerDestination(
                label="SAIR", 
                icon=ft.Icons.EXIT_TO_APP_OUTLINED,
                selected_icon=ft.Icons.LOGOUT
            ),
        ],
        on_change=lambda e: [
            change_page(e.control.controls[e.control.selected_index].label),
            page.close(drawer),
        ],
    )

    # ---------- AppBar ----------
    page.appbar = ft.AppBar(
        leading=ft.IconButton(
            icon=ft.Icons.MENU, 
            icon_color=primary_color,
            on_click=lambda e: page.open(drawer)
        ),
        leading_width=40,
        title=ft.Text("Fábrica do Programador", size=18, weight=ft.FontWeight.BOLD),
        center_title=True,
        bgcolor=background_color,
        toolbar_height=60,
        actions=[
            ft.IconButton(
                icon=ft.Icons.NOTIFICATIONS,
                icon_color=primary_color,
                on_click=lambda e: change_page("NOTIFICAÇÕES"),
                tooltip="Notificações",
            )
        ]
    )

    # ---------- Inicialização ----------
    change_page("INICIO")


ft.app(target=main)

# import flet as ft
# import datetime
# import time
# import threading


# def main(page: ft.Page):
#     # ---------- Configurações da Janela ----------
#     page.title = "Fábrica do Programador"
#     page.theme_mode = ft.ThemeMode.DARK
#     page.window.width = 400
#     page.window.height = 700
#     page.window.min_width = 360
#     page.window.max_width = 500
#     page.window.min_height = 600
#     page.window.max_height = 800
#     page.window.center()
#     page.padding = 0

#     # ---------- Cores e Tema ----------
#     primary_color = ft.Colors.CYAN_400
#     secondary_color = ft.Colors.PURPLE_400
#     background_color = ft.Colors.GREY_900
#     card_color = ft.Colors.GREY_800

#     # ---------- Estados e Dados ----------
#     user_progress = {
#         "mod1": {"progress": 100, "completed": True, "score": 95},
#         "mod2": {"progress": 90, "completed": False, "score": 87},
#         "mod3": {"progress": 65, "completed": False, "score": 72}
#     }

#     notifications = [
#         {"title": "Novo conteúdo disponível", "message": "Módulo 3 atualizado", "read": False},
#         {"title": "Desafio semanal", "message": "Complete 5 exercícios até sexta", "read": True},
#         {"title": "Parabéns!", "message": "Você atingiu 85% de progresso", "read": True}
#     ]

#     # ---------- Funções de Animações ----------
#     def animate_click(container, scale_value=0.95):
#         """Anima o clique em um container"""
#         # Animação de pressionar
#         container.scale = ft.Scale(scale=scale_value)
#         container.update()
        
#         # Reverter animação após um tempo
#         def revert_animation():
#             time.sleep(0.1)
#             container.scale = ft.Scale(scale=1.0)
#             container.update()
        
#         threading.Thread(target=revert_animation, daemon=True).start()

#     # ---------- Componentes Reutilizáveis ----------
#     def create_animated_button(text, icon=None, on_click=None, bgcolor=primary_color, color=ft.Colors.WHITE):
#         container = ft.Container(
#             content=ft.Row(
#                 [
#                     ft.Icon(icon, color=color) if icon else ft.Container(width=0),
#                     ft.Text(text, color=color, weight=ft.FontWeight.BOLD),
#                 ],
#                 alignment=ft.MainAxisAlignment.CENTER,
#                 spacing=10 if icon else 0,
#             ),
#             padding=15,
#             border_radius=10,
#             bgcolor=bgcolor,
#             animate_scale=ft.Animation(100, "easeOut"),
#             scale=ft.Scale(scale=1.0),
#         )
        
#         def handle_click(e):
#             animate_click(container, 0.95)
#             if on_click:
#                 on_click(e)
        
#         container.on_click = handle_click
        
#         return container

#     def create_animated_card(title, subtitle, icon, route=None, on_click_extra=None):
#         container = ft.Container(
#             content=ft.Row(
#                 [
#                     ft.Icon(icon, color=primary_color, size=28),
#                     ft.Column(
#                         [
#                             ft.Text(title, weight=ft.FontWeight.BOLD, size=16),
#                             ft.Text(subtitle, size=12, color=ft.Colors.GREY_400),
#                         ],
#                         expand=True,
#                         spacing=2,
#                     ),
#                     ft.Icon(ft.Icons.CHEVRON_RIGHT, color=ft.Colors.GREY_500),
#                 ],
#                 alignment=ft.MainAxisAlignment.START,
#             ),
#             padding=15,
#             border_radius=10,
#             bgcolor=card_color,
#             animate_scale=ft.Animation(100, "easeOut"),
#             scale=ft.Scale(scale=1.0),
#         )
        
#         def handle_click(e):
#             animate_click(container, 0.98)
#             if route:
#                 change_page(route)
#             if on_click_extra:
#                 on_click_extra(e)
        
#         container.on_click = handle_click
        
#         return ft.Card(
#             elevation=3,
#             content=container,
#             margin=ft.margin.only(bottom=10),
#         )

#     def create_section_header(title):
#         return ft.Container(
#             content=ft.Row(
#                 [
#                     ft.Text(title, size=18, weight=ft.FontWeight.BOLD, color=primary_color),
#                 ],
#                 alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
#             ),
#             margin=ft.margin.only(top=20, bottom=10),
#         )

#     # ---------- Funções dos Botões ----------
#     def show_snackbar(message):
#         page.show_snackbar(ft.SnackBar(content=ft.Text(message), duration=2000))

#     def mark_notification_read(notification):
#         notification["read"] = True
#         show_snackbar("✅ Notificação marcada como lida")
#         change_page("NOTIFICAÇÕES")

#     def mark_all_read():
#         for n in notifications:
#             n["read"] = True
#         show_snackbar("📭 Todas as notificações marcadas como lidas")
#         change_page("NOTIFICAÇÕES")

#     def clear_notifications():
#         notifications.clear()
#         show_snackbar("🗑️ Todas as notificações removidas")
#         change_page("NOTIFICAÇÕES")

#     def start_lesson(module_num):
#         show_snackbar(f"🎬 Iniciando aula do Módulo {module_num}...")

#     def start_exercises(module_num):
#         show_snackbar(f"💪 Abrindo exercícios do Módulo {module_num}...")

#     def start_simulator(module_num):
#         show_snackbar(f"🎯 Iniciando simulado do Módulo {module_num}...")

#     def show_materials(module_num):
#         show_snackbar(f"📚 Mostrando materiais do Módulo {module_num}...")

#     def complete_module(module_num):
#         if module_num in [1, 2, 3]:
#             mod_key = f"mod{module_num}"
#             user_progress[mod_key]["progress"] = 100
#             user_progress[mod_key]["completed"] = True
#             show_snackbar(f"🎉 Módulo {module_num} concluído com sucesso!")
#             change_page("DESEMPENHO")

#     # ---------- Páginas Funcionais ----------
#     def home_page():
#         return ft.Column(
#             [
#                 ft.Container(
#                     content=ft.Column(
#                         [
#                             ft.Icon(ft.Icons.CODE, size=60, color=primary_color),
#                             ft.Text("Fábrica do Programador", 
#                                    size=24, weight=ft.FontWeight.BOLD,
#                                    text_align=ft.TextAlign.CENTER),
#                             ft.Text("Desenvolvendo habilidades, construindo o futuro", 
#                                    size=14, color=ft.Colors.GREY_400,
#                                    text_align=ft.TextAlign.CENTER),
#                         ],
#                         horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                         spacing=10,
#                     ),
#                     padding=20,
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 create_section_header("Módulos de Aprendizado"),
#                 create_animated_card("Módulo 1: Introdução ao Python", 
#                            "Fundamentos da linguagem Python", ft.Icons.PLAY_ARROW, "MOD1"),
#                 create_animated_card("Módulo 2: Estruturas de Controle", 
#                            "Condicionais e loops", ft.Icons.CODE, "MOD2"),
#                 create_animated_card("Módulo 3: Projetos Práticos", 
#                            "Aplicação dos conceitos", ft.Icons.BUILD, "MOD3"),
                
#                 create_section_header("Ações Rápidas"),
#                 ft.Row(
#                     [
#                         create_animated_button("Exercícios", ft.Icons.QUIZ, 
#                                             lambda e: change_page("EXERCICIOS"),
#                                             bgcolor=secondary_color),
#                         create_animated_button("Desafios", ft.Icons.EMOJI_EVENTS,
#                                             lambda e: show_snackbar("🏆 Novos desafios em breve!"),
#                                             bgcolor=ft.Colors.ORANGE_400),
#                     ],
#                     spacing=10,
#                 ),
                
#                 create_section_header("Estatísticas Rápidas"),
#                 ft.Card(
#                     content=ft.Container(
#                         content=ft.Row(
#                             [
#                                 ft.Column(
#                                     [
#                                         ft.Text("85%", size=24, weight=ft.FontWeight.BOLD,
#                                                color=primary_color),
#                                         ft.Text("Progresso", size=12, color=ft.Colors.GREY_400),
#                                     ],
#                                     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                                 ),
#                                 ft.VerticalDivider(width=20),
#                                 ft.Column(
#                                     [
#                                         ft.Text("12", size=24, weight=ft.FontWeight.BOLD,
#                                                color=secondary_color),
#                                         ft.Text("Concluídos", size=12, color=ft.Colors.GREY_400),
#                                     ],
#                                     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                                 ),
#                                 ft.VerticalDivider(width=20),
#                                 ft.Column(
#                                     [
#                                         ft.Text("3", size=24, weight=ft.FontWeight.BOLD,
#                                                color=ft.Colors.ORANGE_400),
#                                         ft.Text("Pendentes", size=12, color=ft.Colors.GREY_400),
#                                     ],
#                                     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                                 ),
#                             ],
#                             alignment=ft.MainAxisAlignment.SPACE_EVENLY,
#                         ),
#                         padding=20,
#                     ),
#                     color=card_color,
#                     margin=ft.margin.only(bottom=20),
#                 ),
#             ],
#             scroll=ft.ScrollMode.AUTO,
#         )

#     def desempenho_page():
#         total_progress = sum(user_progress[mod]["progress"] for mod in user_progress) // len(user_progress)
#         completed_modules = sum(1 for mod in user_progress.values() if mod["completed"])
        
#         return ft.Column(
#             [
#                 ft.Container(
#                     content=ft.Text("📊 Desempenho", size=24, weight=ft.FontWeight.BOLD),
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 ft.Card(
#                     content=ft.Container(
#                         content=ft.Column(
#                             [
#                                 ft.Text("Progresso Geral", size=18, weight=ft.FontWeight.BOLD),
#                                 ft.Container(
#                                     content=ft.ProgressBar(
#                                         value=total_progress/100,
#                                         color=primary_color,
#                                         bgcolor=ft.Colors.GREY_700,
#                                     ),
#                                     height=10,
#                                     border_radius=5,
#                                     margin=ft.margin.only(top=10, bottom=5),
#                                 ),
#                                 ft.Text(f"{total_progress}% completo", size=12, color=ft.Colors.GREY_400),
#                             ]
#                         ),
#                         padding=20,
#                     ),
#                     color=card_color,
#                     margin=ft.margin.only(bottom=15),
#                 ),
                
#                 create_section_header("Módulos Concluídos"),
#                 create_animated_card("Módulo 1: Introdução", 
#                                    f"{user_progress['mod1']['progress']}% concluído - Nota: {user_progress['mod1']['score']}", 
#                                    ft.Icons.CHECK_CIRCLE, "MOD1"),
#                 create_animated_card("Módulo 2: Estruturas", 
#                                    f"{user_progress['mod2']['progress']}% concluído - Nota: {user_progress['mod2']['score']}", 
#                                    ft.Icons.CHECK_CIRCLE, "MOD2"),
#                 create_animated_card("Módulo 3: Projetos", 
#                                    f"{user_progress['mod3']['progress']}% concluído - Nota: {user_progress['mod3']['score']}", 
#                                    ft.Icons.PENDING, "MOD3"),
                
#                 ft.Row(
#                     [
#                         create_animated_button("Exportar Dados", ft.Icons.DOWNLOAD,
#                                             lambda e: show_snackbar("📊 Dados exportados com sucesso!")),
#                         create_animated_button("Compartilhar", ft.Icons.SHARE,
#                                             lambda e: show_snackbar("🔗 Link de compartilhamento copiado!")),
#                     ],
#                     spacing=10,
#                 ),
#             ],
#             scroll=ft.ScrollMode.AUTO,
#         )

#     def notificacoes_page():
#         unread_count = sum(1 for n in notifications if not n["read"])
        
#         return ft.Column(
#             [
#                 ft.Container(
#                     content=ft.Row(
#                         [
#                             ft.Text("🔔 Notificações", size=24, weight=ft.FontWeight.BOLD),
#                             ft.Container(
#                                 content=ft.Text(str(unread_count), color=ft.Colors.WHITE, size=12),
#                                 bgcolor=ft.Colors.RED_400 if unread_count > 0 else ft.Colors.GREY_600,
#                                 padding=ft.padding.symmetric(horizontal=8, vertical=2),
#                                 border_radius=10,
#                             ) if unread_count > 0 else ft.Container()
#                         ],
#                         alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
#                     ),
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 *[
#                     create_animated_card(
#                         n["title"], 
#                         n["message"], 
#                         ft.Icons.NOTIFICATIONS_ACTIVE if not n["read"] else ft.Icons.NOTIFICATIONS,
#                         on_click_extra=lambda e, n=n: mark_notification_read(n)
#                     ) for n in notifications
#                 ],
                
#                 ft.Row(
#                     [
#                         create_animated_button("Marcar Todas como Lidas", ft.Icons.MARK_AS_UNREAD,
#                                             lambda e: mark_all_read()),
#                         create_animated_button("Limpar Todas", ft.Icons.DELETE,
#                                             lambda e: clear_notifications()),
#                     ],
#                     spacing=10,
#                 ),
#             ],
#             scroll=ft.ScrollMode.AUTO,
#         )

#     def modulo_page(num, titulo, descricao):
#         mod_key = f"mod{num}"
#         progress = user_progress[mod_key]["progress"]
#         score = user_progress[mod_key]["score"]
#         completed = user_progress[mod_key]["completed"]
        
#         return ft.Column(
#             [
#                 ft.Container(
#                     content=ft.Column(
#                         [
#                             ft.Text(f"Módulo {num}", size=16, color=primary_color),
#                             ft.Text(titulo, size=22, weight=ft.FontWeight.BOLD),
#                         ]
#                     ),
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 ft.Card(
#                     content=ft.Container(
#                         content=ft.Column(
#                             [
#                                 ft.Text("Descrição", size=18, weight=ft.FontWeight.BOLD,
#                                        color=primary_color),
#                                 ft.Text(descricao, size=14, color=ft.Colors.GREY_300),
#                             ]
#                         ),
#                         padding=20,
#                     ),
#                     color=card_color,
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 ft.Card(
#                     content=ft.Container(
#                         content=ft.Column(
#                             [
#                                 ft.Text("Progresso do Módulo", size=16, weight=ft.FontWeight.BOLD),
#                                 ft.Row(
#                                     [
#                                         ft.Text(f"{progress}%", size=14, color=primary_color),
#                                         ft.Text("concluído", size=14, color=ft.Colors.GREY_400),
#                                         ft.Text(f"Nota: {score}", size=14, color=secondary_color),
#                                     ],
#                                     alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
#                                 ),
#                                 ft.Container(
#                                     content=ft.ProgressBar(
#                                         value=progress/100,
#                                         color=primary_color,
#                                         bgcolor=ft.Colors.GREY_700,
#                                     ),
#                                     height=8,
#                                     border_radius=4,
#                                     margin=ft.margin.only(top=10),
#                                 ),
#                             ]
#                         ),
#                         padding=20,
#                     ),
#                     color=card_color,
#                     margin=ft.margin.only(bottom=20),
#                 ),
                
#                 create_section_header("Ações do Módulo"),
#                 ft.Row(
#                     [
#                         create_animated_button("Iniciar Aula", ft.Icons.PLAY_ARROW,
#                                             lambda e: start_lesson(num)),
#                         create_animated_button("Exercícios", ft.Icons.QUIZ,
#                                             lambda e: start_exercises(num)),
#                     ],
#                     spacing=10,
#                 ),
                
#                 ft.Row(
#                     [
#                         create_animated_button("Simulado", ft.Icons.ASSESSMENT,
#                                             lambda e: start_simulator(num)),
#                         create_animated_button("Materiais", ft.Icons.BOOK,
#                                             lambda e: show_materials(num)),
#                     ],
#                     spacing=10,
#                 ),
                
#                 if not completed:
#                     ft.Container(
#                         content=create_animated_button("🎉 Concluir Módulo", ft.Icons.CELEBRATION,
#                                                     lambda e: complete_module(num),
#                                                     bgcolor=ft.Colors.GREEN_400),
#                         margin=ft.margin.only(top=20),
#                     ),
                
#                 ft.Container(height=20),
                
#                 create_animated_button("⬅ Voltar para Desempenho", ft.Icons.ARROW_BACK,
#                                     lambda e: change_page("DESEMPENHO"),
#                                     bgcolor=ft.Colors.GREY_700),
#             ],
#             scroll=ft.ScrollMode.AUTO,
#         )

#     # ---------- Função de navegação ----------
#     def change_page(route: str):
#         page.views.clear()
        
#         if route == "INICIO":
#             content = home_page()
#         elif route == "DESEMPENHO":
#             content = desempenho_page()
#         elif route == "NOTIFICAÇÕES":
#             content = notificacoes_page()
#         elif route == "EXERCICIOS":
#             content = ft.Column(
#                 [
#                     ft.Text("📝 Exercícios", size=24, weight=ft.FontWeight.BOLD),
#                     ft.Text("Página de exercícios em desenvolvimento...", size=16),
#                     create_animated_button("Voltar", ft.Icons.ARROW_BACK,
#                                         lambda e: change_page("INICIO"))
#                 ],
#                 alignment=ft.MainAxisAlignment.CENTER,
#                 horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#             )
#         elif route == "MOD1":
#             content = modulo_page(1, "Introdução ao Python", 
#                                 "Aprenda os fundamentos da programação Python: variáveis, tipos de dados, operadores e sintaxe básica.")
#         elif route == "MOD2":
#             content = modulo_page(2, "Estruturas de Controle", 
#                                 "Domine condicionais (if/else), loops (while/for) e lógica de programação.")
#         elif route == "MOD3":
#             content = modulo_page(3, "Projetos Práticos", 
#                                 "Desenvolva projetos reais aplicando os conceitos aprendidos.")
#         else:
#             content = ft.Column(
#                 [
#                     ft.Icon(ft.Icons.CONSTRUCTION, size=60, color=ft.Colors.ORANGE_400),
#                     ft.Text("Em Desenvolvimento", size=20, weight=ft.FontWeight.BOLD),
#                     ft.Text(f"A página {route} está em construção...", 
#                            size=14, color=ft.Colors.GREY_400),
#                     create_animated_button("Voltar ao Início", ft.Icons.HOME,
#                                         lambda e: change_page("INICIO"))
#                 ],
#                 alignment=ft.MainAxisAlignment.CENTER,
#                 horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                 height=400,
#             )
        
#         page.views.append(ft.View(route, [content]))
#         page.update()

#     # ---------- Drawer (menu lateral) ----------
#     drawer = ft.NavigationDrawer(
#         bgcolor=card_color,
#         indicator_color=primary_color,
#         controls=[
#             ft.Container(
#                 content=ft.Column(
#                     [
#                         ft.Icon(ft.Icons.CODE, size=40, color=primary_color),
#                         ft.Text("Fábrica do Programador", 
#                                size=16, weight=ft.FontWeight.BOLD),
#                         ft.Text("v1.0.0", size=10, color=ft.Colors.GREY_500),
#                     ],
#                     horizontal_alignment=ft.CrossAxisAlignment.CENTER,
#                     spacing=5,
#                 ),
#                 padding=20,
#                 margin=ft.margin.only(bottom=10),
#             ),
#             ft.Divider(height=20),
#             ft.NavigationDrawerDestination(
#                 label="INICIO", 
#                 icon=ft.Icons.HOME_ROUNDED,
#                 selected_icon=ft.Icons.HOME
#             ),
#             ft.NavigationDrawerDestination(
#                 label="DESEMPENHO", 
#                 icon=ft.Icons.BAR_CHART_OUTLINED,
#                 selected_icon=ft.Icons.BAR_CHART
#             ),
#             ft.NavigationDrawerDestination(
#                 label="NOTIFICAÇÕES", 
#                 icon=ft.Icons.NOTIFICATIONS_OUTLINED,
#                 selected_icon=ft.Icons.NOTIFICATIONS_ACTIVE
#             ),
#             ft.Divider(height=20),
#             ft.NavigationDrawerDestination(
#                 label="AMIGOS", 
#                 icon=ft.Icons.PEOPLE_OUTLINE,
#                 selected_icon=ft.Icons.PEOPLE
#             ),
#             ft.NavigationDrawerDestination(
#                 label="SUPORTE", 
#                 icon=ft.Icons.LIVE_HELP_OUTLINED,
#                 selected_icon=ft.Icons.LIVE_HELP
#             ),
#             ft.NavigationDrawerDestination(
#                 label="CONFIGURAÇÕES", 
#                 icon=ft.Icons.SETTINGS_OUTLINED,
#                 selected_icon=ft.Icons.SETTINGS
#             ),
#             ft.Divider(height=20),
#             ft.NavigationDrawerDestination(
#                 label="SAIR", 
#                 icon=ft.Icons.EXIT_TO_APP_OUTLINED,
#                 selected_icon=ft.Icons.LOGOUT
#             ),
#         ],
#         on_change=lambda e: [
#             change_page(e.control.controls[e.control.selected_index].label),
#             page.close(drawer),
#         ],
#     )

#     # ---------- AppBar ----------
#     page.appbar = ft.AppBar(
#         leading=ft.IconButton(
#             icon=ft.Icons.MENU, 
#             icon_color=primary_color,
#             on_click=lambda e: page.open(drawer)
#         ),
#         leading_width=40,
#         title=ft.Text("Fábrica do Programador", size=18, weight=ft.FontWeight.BOLD),
#         center_title=True,
#         bgcolor=background_color,
#         toolbar_height=60,
#         actions=[
#             ft.IconButton(
#                 icon=ft.Icons.NOTIFICATIONS,
#                 icon_color=primary_color,
#                 on_click=lambda e: change_page("NOTIFICAÇÕES"),
#                 tooltip="Notificações",
#             )
#         ]
#     )

#     # ---------- Inicialização ----------
#     change_page("INICIO")


# ft.app(target=main)