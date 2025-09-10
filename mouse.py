import pyautogui
import time
import random
import threading
from collections import defaultdict
import keyboard

# --- Configuration ---
# Restrict mouse movement to a rectangle (left, top, width, height)
RESTRICTED_AREA = {
    'left': 200,  # X start
    'top': 200,   # Y start
    'width': 800, # Width of area
    'height': 600 # Height of area
}

# Enable stealth mode for more human-like movement
STEALTH_MODE = True


class MouseController:
    def __init__(self):
        self.click_count = defaultdict(int)
        self.total_clicks = 0
        self.running = False
        self.movement_enabled = True
        self.stealth_mode = STEALTH_MODE
        self.restricted_area = RESTRICTED_AREA

        # Configurações de segurança do pyautogui
        pyautogui.FAILSAFE = True  # Move o mouse para o canto superior esquerdo para parar
        pyautogui.PAUSE = 0.1

    def start_monitoring(self):
        """Inicia o monitoramento de clicks e movimento do mouse"""
        self.running = True
        print("🖱️  Iniciando monitoramento do mouse...")
        print("📊 Estatísticas serão exibidas a cada 5 segundos")
        print("🛑 Para parar: mova o mouse para o canto superior esquerdo ou pressione Ctrl+C")
        print("🔄 Para pausar/retomar movimento: pressione ESPAÇO")
        print("-" * 60)

        # Thread para movimento automático do mouse
        movement_thread = threading.Thread(target=self.auto_move_mouse)
        movement_thread.daemon = True
        movement_thread.start()

        # Thread para clicks automáticos
        click_thread = threading.Thread(target=self.auto_click)
        click_thread.daemon = True
        click_thread.start()

        # Thread para estatísticas
        stats_thread = threading.Thread(target=self.show_stats)
        stats_thread.daemon = True
        stats_thread.start()

        # Configurar listener para tecla ESPAÇO
        keyboard.add_hotkey('space', self.toggle_movement)

        try:
            while self.running:
                time.sleep(0.1)
        except KeyboardInterrupt:
            self.stop_monitoring()

    def _stealth_jitter(self, x, y):
        # Add small random jitter to coordinates for stealth mode
        jitter_x = x + random.randint(-10, 10)
        jitter_y = y + random.randint(-10, 10)
        return jitter_x, jitter_y

    def auto_move_mouse(self):
        """Move o mouse automaticamente em padrões aleatórios, com modo stealth opcional"""
        while self.running:
            try:
                if self.movement_enabled:
                    screen_width, screen_height = pyautogui.size()
                    x = random.randint(
                        self.restricted_area['left'],
                        self.restricted_area['left'] + self.restricted_area['width']
                    )
                    y = random.randint(
                        self.restricted_area['top'],
                        self.restricted_area['top'] + self.restricted_area['height']
                    )
                    if self.stealth_mode:
                        x, y = self._stealth_jitter(x, y)
                        duration = random.uniform(0.7, 2.5)
                        steps = random.randint(2, 5)
                        last_pos = pyautogui.position()
                        for i in range(steps):
                            inter_x = int(last_pos[0] + (x - last_pos[0]) * (i + 1) / steps)
                            inter_y = int(last_pos[1] + (y - last_pos[1]) * (i + 1) / steps)
                            inter_x, inter_y = self._stealth_jitter(inter_x, inter_y)
                            pyautogui.moveTo(inter_x, inter_y, duration=duration / steps)
                            time.sleep(random.uniform(0.01, 0.15))
                    else:
                        duration = random.uniform(0.5, 2.0)
                        pyautogui.moveTo(x, y, duration=duration)
                    # Pausa entre movimentos
                    if self.stealth_mode:
                        time.sleep(random.uniform(1.2, 4.0))
                    else:
                        time.sleep(random.uniform(1, 3))
                else:
                    time.sleep(0.5)

            except pyautogui.FailSafeException:
                print("\n🛑 Fail-safe ativado! Parando o programa...")
                self.stop_monitoring()
                break
            except Exception as e:
                print(f"Erro no movimento do mouse: {e}")
                time.sleep(1)

    def _hold_click(self, button='left', hold_time=0.7):
        pyautogui.mouseDown(button=button)
        time.sleep(hold_time)
        pyautogui.mouseUp(button=button)

    def auto_click(self):
        """Performs random clicks, including double and hold clicks, with stealth mode support"""
        while self.running:
            try:
                if self.movement_enabled:
                    # Stealth mode: more human-like intervals
                    if self.stealth_mode:
                        time.sleep(random.uniform(3.5, 9.5))
                    else:
                        time.sleep(random.uniform(3, 8))

                    if self.running and self.movement_enabled:
                        click_type = random.choices(
                            ['left', 'right', 'middle', 'double', 'hold'],
                            weights=[0.5, 0.15, 0.1, 0.15, 0.1], k=1
                        )[0]
                        if click_type == 'left':
                            pyautogui.click()
                        elif click_type == 'right':
                            pyautogui.rightClick()
                        elif click_type == 'middle':
                            pyautogui.middleClick()
                        elif click_type == 'double':
                            pyautogui.doubleClick()
                        elif click_type == 'hold':
                            self._hold_click(button='left', hold_time=random.uniform(0.5, 1.5))
                        self.click_count[click_type] += 1
                        self.total_clicks += 1
                        print(f"🖱️  Click {click_type} realizado! Total: {self.total_clicks}")
                else:
                    time.sleep(1)

            except pyautogui.FailSafeException:
                self.stop_monitoring()
                break
            except Exception as e:
                print(f"Erro no click: {e}")
                time.sleep(1)

    def toggle_movement(self):
        """Alterna entre pausar e retomar o movimento do mouse"""
        self.movement_enabled = not self.movement_enabled
        status = "RETOMADO" if self.movement_enabled else "PAUSADO"
        print(f"\n🔄 Movimento do mouse {status}")

    def show_stats(self):
        """Exibe estatísticas periodicamente"""
        while self.running:
            time.sleep(5)
            if self.running:
                self.print_statistics()

    def print_statistics(self):
        """Imprime as estatísticas atuais"""
        print("\n" + "=" * 50)
        print("📊 ESTATÍSTICAS ATUAIS")
        print("=" * 50)
        print(f"🖱️  Total de clicks: {self.total_clicks}")

        if self.click_count:
            print("📋 Detalhamento por tipo de click:")
            for click_type, count in self.click_count.items():
                percentage = (count / self.total_clicks) * 100 if self.total_clicks > 0 else 0
                print(f"   • {click_type.capitalize()}: {count} ({percentage:.1f}%)")

        # Mostrar posição atual do mouse
        x, y = pyautogui.position()
        print(f"📍 Posição atual do mouse: ({x}, {y})")
        print(f"🔄 Movimento: {'ATIVO' if self.movement_enabled else 'PAUSADO'}")
        print("=" * 50)

    def stop_monitoring(self):
        """Para o monitoramento"""
        self.running = False
        print("\n🛑 Parando monitoramento...")
        self.print_final_stats()

    def print_final_stats(self):
        """Imprime estatísticas finais"""
        print("\n" + "=" * 60)
        print("📊 RELATÓRIO FINAL")
        print("=" * 60)
        print(f"🖱️  Total de clicks realizados: {self.total_clicks}")

        if self.click_count:
            print("\n📋 Resumo por tipo de click:")
            for click_type, count in sorted(self.click_count.items()):
                percentage = (count / self.total_clicks) * 100 if self.total_clicks > 0 else 0
                print(f"   • {click_type.capitalize()}: {count} clicks ({percentage:.1f}%)")

        print("\n✅ Programa finalizado com sucesso!")
        print("=" * 60)


def main():
    """Função principal"""
    print("🖱️  CONTROLADOR DE MOUSE COM CONTADOR DE CLICKS")
    print("=" * 60)
    print("Este script irá:")
    print("• Mover o mouse automaticamente pela tela")
    print("• Realizar clicks aleatórios (esquerdo, direito, meio)")
    print("• Contabilizar todos os clicks realizados")
    print("• Exibir estatísticas em tempo real")

    print("• ESPAÇO: Pausar/retomar movimento")
    print("• Mover mouse para canto superior esquerdo: Parar programa")
    print("• Ctrl+C: Forçar parada")

    try:
        input("\nPressione ENTER para começar...")
        controller = MouseController()
        controller.start_monitoring()
    except KeyboardInterrupt:
        print("\n🛑 Programa interrompido pelo usuário")
    except ImportError as e:
        print(f"❌ Erro: {e}")
        print("Para instalar as dependências necessárias, execute:")
        print("pip install pyautogui keyboard")


if __name__ == "__main__":
    main()