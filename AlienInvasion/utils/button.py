import pygame.font


class Button:

    def __init__(self, ai_game, msg):
        """初始化按钮属性"""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # 设置按钮属性及其他设置
        self.width, self.height = 200, 50
        self.button_color = (0, 255, 0)
        self.text_color = (255, 0, 255)
        self.font = pygame.font.SysFont(None, 48)

        # 创建按钮的rect属性及位置
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.centerx = self.screen_rect.centerx
        self.rect.centery = self.screen_rect.centery + 150

        # 按钮的标签只需创建一次
        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """将msg渲染成图像并使其再在按钮上居中"""
        self.msg_image = self.font.render(
            msg, False, self.text_color, self.button_color)

        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        # 绘制一个用颜色填充的按钮，再绘制文本
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)
