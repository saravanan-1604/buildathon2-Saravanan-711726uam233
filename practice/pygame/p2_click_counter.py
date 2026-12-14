"""
🟡 MEDIUM · Exercise P2: Click counter
Task: count mouse clicks anywhere in the window, and show the count as text in the middle.

There is NO solution for this one: you write it. The starter code below already runs
(a dark window that you can close). Do the TODOs one at a time and run it after each one.

Run it (terminal in the practice/pygame folder):
    python p2_click_counter.py

Stuck? Ask your AI tutor: "I'm on TODO 1 of practice P2. Give me one hint, not the answer."
"""
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Click Counter")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 72)

clicks = 0
points = []
running = True
while running:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # TODO 1: if this event is a mouse click, add 1 to clicks.
        #   Hint: look at how QUIT is checked above. The mouse-click event is pygame.MOUSEBUTTONDOWN
        if event.type == pygame.MOUSEBUTTONDOWN:
            clicks += 1
            points.append(event.pos)
    # 3. DRAW
    screen.fill((30, 30, 46))
    
    # TODO 2: show the text "Clicks: 5" (with the real number) in the middle of the window.
    #   Hint: text is made in two steps:
    #         text = font.render(f"...", True, (255, 255, 255))     -> turns words into a picture
    #         screen.blit(text, text.get_rect(center=(400, 300)))  -> sticks it on the screen
    text = font.render(f"Clicks: {clicks}",True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=(400, 300)))
    # TODO 3 (extra): draw a small circle wherever you click.
    #   Hint: event.pos gives the (x, y) of the click. Remember it in a list, then in DRAW:
    #         pygame.draw.circle(screen, (255, 200, 0), (x, y), 10)
    for p in points:
        pygame.draw.circle(screen, (255, 200, 0), p, 10)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
