class MainMenu:
    def __init__(self,pygame,screen):
        self.pygame = pygame
        self.screen = screen
   
    def create_menu(self,event,state):
        target_screen = self.screen
        target_screen.fill("black")
        font = self.pygame.font.SysFont(self.font_style, self.font_size, bold=True)
        start_surface = font.render("Start Game", True, (255, 255, 255))
        quit_surface = font.render("Quit Game", True, (255, 255, 255))

        start_rect = start_surface.get_rect(center=(target_screen.get_width() // 2, target_screen.get_height() // 2 + 20))
        quit_rect = quit_surface.get_rect(center=(target_screen.get_width() // 2, target_screen.get_height() // 2 + 60))
        target_screen.blit(start_surface, start_rect)
        target_screen.blit(quit_surface, quit_rect)
        self.pygame.display.flip()
        x,y = self.pygame.mouse.get_pos()
        if event.type == self.pygame.MOUSEBUTTONUP:
            if start_rect.collidepoint(x,y):
                return "Game"
        return "Menu"
       

        