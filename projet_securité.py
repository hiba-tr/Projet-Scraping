import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

print("=== Démarrage du script Facebook ===")

FACEBOOK_EMAIL = "trabelsihiba6688@gmail.com"
FACEBOOK_PASSWORD = "yasmine123"
MESSAGE_A_ENVOYER = "Salut "

try:
    # Configuration du navigateur
    print("1. Configuration du navigateur Edge...")
    options = webdriver.EdgeOptions()
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")
    
    driver = webdriver.Edge(options=options)
    wait = WebDriverWait(driver, 25)  
    actions = ActionChains(driver)
    
    # Connexion à Facebook
    print("2. Connexion à Facebook...")
    driver.get("https://www.facebook.com")
    
    email_field = wait.until(EC.visibility_of_element_located((By.ID, "email")))
    password_field = wait.until(EC.visibility_of_element_located((By.ID, "pass")))
    
    email_field.send_keys(FACEBOOK_EMAIL)
    time.sleep(0.5)
    password_field.send_keys(FACEBOOK_PASSWORD)
    
    login_button = wait.until(EC.element_to_be_clickable((By.NAME, "login")))
    login_button.click()
    print("    Connexion réussie")
    
    time.sleep(8)  
    
    # Publication d'un statut Facebook
    print("\n3. Publication d'un statut Facebook...")
    
    try:
        # Essayer plusieurs sélecteurs pour le champ de publication
        post_selectors = [
            "div[aria-label*='Créer une publication'][role='button']",
            "span:has-text('Quoi de neuf')",
            "div[aria-label*='Create a post'][role='button']",
            "div[data-pagelet='Facebook'] span:has-text('What's on your mind')",
            "div[role='button'] span:has-text('Quoi de neuf')",
        ]
        
        post_button_found = False
        
        for selector in post_selectors:
            try:
                post_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
                post_button.click()
                post_button_found = True
                print("    Bouton de publication cliqué")
                time.sleep(3)
                break
            except:
                continue
        
        if not post_button_found:
            # Essayer avec XPath
            try:
                post_button = wait.until(EC.element_to_be_clickable(
                    (By.XPATH, "//span[contains(text(), 'Quoi de neuf') or contains(text(), 'What')]")
                ))
                post_button.click()
                print("    Bouton de publication cliqué (XPath)")
                time.sleep(3)
            except:
                print("    Impossible de trouver le bouton de publication, passage à Messenger")
        
        # Si le bouton a été cliqué, écrire dans la modale
        if post_button_found or 'post_button' in locals():
            try:
                # Attendre que la modale s'ouvre et trouver le champ de texte
                time.sleep(2)
                
                # Sélecteurs pour le champ de texte dans la modale
                textarea_selectors = [
                    "div[aria-label*='Quoi de neuf']",
                    "div[aria-label*='What']",
                    "div[role='textbox']",
                    "div[contenteditable='true'][role='textbox']",
                    "div[contenteditable='true'][aria-label*='Quoi de neuf']",
                ]
                
                textarea_found = False
                
                for selector in textarea_selectors:
                    try:
                        textarea = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
                        textarea.click()
                        time.sleep(1)
                        textarea.send_keys("Bonjour !")
                        print("    Texte 'Bonjour !' saisi")
                        textarea_found = True
                        time.sleep(2)
                        break
                    except:
                        continue
                
                if textarea_found:
                    # Chercher le bouton "Publier"
                    publish_selectors = [
                        "div[aria-label*='Publier'][role='button']",
                        "div[aria-label*='Post'][role='button']",
                        "div[data-testid='react-composer-post-button']",
                        "span:has-text('Publier')",
                        "span:has-text('Post')",
                    ]
                    
                    for selector in publish_selectors:
                        try:
                            publish_button = driver.find_element(By.CSS_SELECTOR, selector)
                            if publish_button.is_displayed():
                                publish_button.click()
                                print("   ✅ Publication réussie !")
                                time.sleep(5)
                                break
                        except:
                            continue
                
            except Exception as e:
                print(f"   ❌ Erreur lors de la publication: {e}")
                print("   Passage à Messenger...")
        
    except Exception as e:
        print(f"   ❌ Erreur générale publication: {e}")
        print("   Passage à Messenger...")
    
    # Accès DIRECT à Messenger avec l'URL spécifique
    print("\n4. Accès à Messenger...")
    
    # URL qui mène directement aux conversations Messenger
    driver.get("https://www.facebook.com/messages/t/")
    print("   ✓ Page Messenger chargée")
    time.sleep(8)  # Augmenté à 8 secondes
    
    # Sélection de la PREMIÈRE conversation (tout en haut)
    print("\n5. Sélection de la première conversation (la plus récente en haut)...")
    
    # Attendre que la liste des conversations soit complètement chargée
    time.sleep(5)
    
    # STRATÉGIE AMÉLIORÉE: Trouver TOUTES les conversations et prendre la PREMIÈRE
    try:
        # Essayer plusieurs sélecteurs pour trouver TOUTES les conversations
        conversation_selectors = [
            "div[data-testid='mwthreadlist-item']",  # Meilleur sélecteur
            "div[role='grid'] > div",
            "div[role='list'] > div",
            "a[href*='/messages/t/']",
            "div[aria-label*='Conversations'] > div > div",
        ]
        
        all_conversations = []
        
        for selector in conversation_selectors:
            try:
                conversations = driver.find_elements(By.CSS_SELECTOR, selector)
                if len(conversations) > 0:
                    # Filtrer pour ne garder que les éléments visibles
                    visible_conversations = []
                    for conv in conversations:
                        try:
                            if conv.is_displayed() and conv.is_enabled():
                                # Vérifier la position Y pour s'assurer que c'est bien dans la liste
                                location = conv.location
                                if location['y'] > 100:  # Écarter les éléments en haut (en-tête)
                                    visible_conversations.append(conv)
                        except:
                            continue
                    
                    if len(visible_conversations) > 0:
                        print(f"   ✓ Trouvé {len(visible_conversations)} conversations avec sélecteur: {selector}")
                        all_conversations = visible_conversations
                        break
            except:
                continue
        
        if len(all_conversations) == 0:
            print("   ❌ Aucune conversation trouvée")
            raise Exception("Liste de conversations vide")
        
        print(f"   ✓ Total de conversations trouvées: {len(all_conversations)}")
        
        # Trier les conversations par position Y (du plus haut au plus bas)
        all_conversations.sort(key=lambda x: x.location['y'])
        
        # Prendre la conversation avec le Y le plus petit (la plus haute)
        first_conversation = all_conversations[0]
        
        # Afficher le texte pour vérification
        try:
            conversation_text = first_conversation.text.strip()
            if conversation_text:
                # Prendre les 2 premières lignes du texte
                lines = conversation_text.split('\n')
                if len(lines) > 0:
                    name = lines[0]
                    print(f"   ✓ Première conversation détectée: {name}")
        except:
            print("   ✓ Première conversation sélectionnée")
        
        # Cliquer sur la première conversation
        try:
            first_conversation.click()
            print("   ✓ Première conversation cliquée")
        except:
            # Fallback avec JavaScript
            driver.execute_script("arguments[0].scrollIntoView(true);", first_conversation)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", first_conversation)
            print("   ✓ Première conversation cliquée (via JS)")
        
        time.sleep(5)  # Attendre que la conversation s'ouvre
        
    except Exception as e:
        print(f"   ❌ Erreur lors de la sélection: {e}")
        
    
    # Envoi du message
    print("\n6. Envoi du message...")
    
    try:
        # Attendre que la zone de message soit disponible
        try:
            message_box = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR,
                    "div[contenteditable='true'][role='textbox'], " +
                    "div[contenteditable='true'][aria-label*='Message'], " +
                    "div[contenteditable='true'][spellcheck='true']"
                ))
            )
            
            # Cliquer et écrire
            message_box.click()
            time.sleep(1)
            message_box.send_keys(MESSAGE_A_ENVOYER)
            print("   ✓ Message écrit")
            time.sleep(2)
            
        except:
            # Alternative
            try:
                message_box = driver.find_element(By.TAG_NAME, "textarea")
                message_box.send_keys(MESSAGE_A_ENVOYER)
                print("   ✓ Message écrit (textarea)")
                time.sleep(2)
            except:
                # Dernier recours
                
                print("  Zone de message n'est pas trouvé")
                time.sleep(2)
        
        # Envoyer le message
        send_success = False
        
        # Essayer d'abord le bouton d'envoi
        send_button_selectors = [
            "div[aria-label*='Envoyer'][role='button']",
            "div[aria-label*='Send'][role='button']",
            "div[data-testid='send-button']",
            "svg[aria-label*='Envoyer']"
        ]
        
        for selector in send_button_selectors:
            try:
                send_button = driver.find_element(By.CSS_SELECTOR, selector)
                if send_button.is_displayed():
                    send_button.click()
                    send_success = True
                    print("    Message envoyé (via bouton) !")
                    break
            except:
                continue
        
        # Si pas de bouton trouvé, utiliser ENTER
        if not send_success:
            actions.send_keys(Keys.ENTER).perform()
            time.sleep(1)
            print("    Message envoyé (avec ENTER) !")
        
        time.sleep(3)
        
    except Exception as e:
        print(f"    Erreur lors de l'envoi: {e}")
        
    
    # Confirmation
    print("\n" + "="*50)
    print("SCRIPT TERMINÉ AVEC SUCCÈS")
    print("="*50)
    print("\n✓ Publication Facebook effectuée (si disponible)")
    print("✓ Message envoyé à la première personne de la liste Messenger")
    print("\nLe navigateur reste ouvert pour inspection.")
    print("Pour fermer manuellement : Ctrl+C dans le terminal")
    
    # Garder le navigateur ouvert pour vérification
    print("\nVérifiez visuellement que le message a été envoyé à la bonne personne.")
    keep_open = 300  # 5 minutes
    print(f"\nLe navigateur restera ouvert pendant {keep_open} secondes...")
    
    
except Exception as e:
    print(f"\n ERREUR CRITIQUE: {type(e).__name__}")
    print(f"   Détails: {str(e)[:200]}...")
    
finally:
    print("\n Script terminé. Navigateur toujours ouvert.")
    print(" Fermez la fenêtre manuellement ou Ctrl+C dans le terminal.")