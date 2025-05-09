import os
import csv
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# Inicializa o driver via Selenium Manager (Selenium>=4)
driver = webdriver.Chrome()  
driver.maximize_window()

# Caminho para o CSV de dados
csv_path = os.path.join(os.path.dirname(__file__), 'data', 'data.csv')

with open(csv_path, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        driver.get('https://demoqa.com/automation-practice-form')
        time.sleep(1)

        # Campos de texto
        driver.find_element(By.ID, 'firstName').send_keys(row['first_name'])
        driver.find_element(By.ID, 'lastName').send_keys(row['last_name'])
        driver.find_element(By.ID, 'userEmail').send_keys(row['email'])

        # Gênero
        driver.find_element(By.XPATH, f"//label[text()='{row['gender'].title()}']").click()

        # Telefone
        driver.find_element(By.ID, 'userNumber').send_keys(row['mobile'])

        # Data de nascimento
        dob = driver.find_element(By.ID, 'dateOfBirthInput')
        dob.click()
        dob.clear()
        dob.send_keys(row['date_of_birth'] + '\n')

        # Subjects
        sub_input = driver.find_element(By.ID, 'subjectsInput')
        for subj in row['subjects'].split(';'):
            sub_input.send_keys(subj, '\n')

        # Hobbies
        for hobby in row['hobbies'].split(';'):
            driver.find_element(By.XPATH, f"//label[text()='{hobby}']").click()

        # Upload de imagem
        img_path = os.path.join(os.path.dirname(__file__), 'imagens', row['picture'])
        driver.find_element(By.ID, 'uploadPicture').send_keys(img_path)

        # Endereço
        driver.find_element(By.ID, 'currentAddress').send_keys(row['address'])

        # State e City (autocomplete)
        driver.find_element(By.ID, 'react-select-3-input').send_keys(row['state'], '\n')
        driver.find_element(By.ID, 'react-select-4-input').send_keys(row['city'], '\n')

        # Submissão
        driver.find_element(By.ID, 'submit').click()
        time.sleep(2)
        driver.find_element(By.ID, 'closeLargeModal').click()
        time.sleep(1)

driver.quit()
