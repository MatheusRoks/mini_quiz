from clear import clear_terminal
import random


def generate_question(difficulty):
    operators = ['+', '-', '*', '/']
    number1 = random.randint(1, 10)
    number2 = random.randint(1, 10)
    number3 = random.randint(1, 10)
    op1 = random.choice(operators)
    op2 = random.choice(operators)
    
    if difficulty == '1':
        question_string = f"{number1} {op1} {number2}"
    elif difficulty == '2':
        question_string = f"{number1} {op1} {number2} {op2} {number3}"
    else:
        question_string = random.choice([
            f"{-number1} {op1} ({number2} {op2} {number3})",
            f"{number1} {op1} ({-number2} {op2} {number3})",
            f"{number1} {op1} ({number2} {op2} {-number3})",
            f"{number1} {op1} ({number2} {op2} {number3})",
            f"({number1} {op1} {number2}) {op2} {number3}",
            f"({-number1} {op1} {number2}) {op2} {number3}",
            f"({number1} {op1} {-number2}) {op2} {number3}",
            f"({number1} {op1} {number2}) {op2} {-number3}",
            f"{-number1} {op1} {number2} {op2} {number3}",
            f"{number1} {op1} {-number2} {op2} {number3}",
            f"{number1} {op1} {number2} {op2} {-number3}",
 
        ])
    
    try:
        result = eval(question_string)
        if isinstance(result, float):
            result = round(result, 2)
    except ZeroDivisionError:
        return generate_question(difficulty)
    
    return (question_string, result)

def create_question_data(difficulty):
    question_text, correct_answer = generate_question(difficulty)
    options = [correct_answer]
    while len(options) < 4:
        distractor = correct_answer + random.randint(-5, 5)
        if distractor != correct_answer and distractor not in options:
            options.append(distractor)

    random.shuffle(options)
    
    return {
        "question": f'Qual é o resultado da expressão {question_text}?',
        "options": options,
        "answer": correct_answer,
        "explanation": f"A expressão é avaliada seguindo a ordem das operações. Portanto, o resultado é {correct_answer}.",
    }

def run_quiz():
    clear_terminal()
    print("Bem-vindo ao Quiz de Python!")
    print("Vamos ver quantas perguntas você acerta!")
    score = 0
    difficulty = input("Escolha a dificuldade ([1]fácil, [2]médio, [3]difícil): ")

    if difficulty not in ['1', '2', '3']:
        print("Dificuldade inválida. Usando 'fácil' por padrão.")
        difficulty = '1'

    quantity = input("Quantas perguntas você gostaria de responder? (Digite um número): ")
    try:
        quantity = int(quantity)
        if quantity <= 0:
            raise ValueError("O número deve ser maior que zero.")
    except ValueError as e:
        print(f"Entrada inválida: {e}. Usando 5 perguntas por padrão.")
        quantity = 5


    input("Aperte Enter para começar...")

    exercice = [create_question_data(difficulty) for _ in range(quantity)]

    random.shuffle(exercice)
    
    for question_data in exercice:
        clear_terminal()
        print("\n" + question_data['question'])

        for i, option in enumerate(question_data['options'], 1):
            print(f'{i}) {option}')

        user_answer_value = None
        
        while True:
            answer_input = input("\nDigite o número da resposta: ")
            if answer_input.isdigit():
                answer_index = int(answer_input)
                if 1 <= answer_index <= len(question_data['options']):
                    user_answer_value = question_data['options'][answer_index - 1]
                    break
                else:
                    print("Por favor, digite um número entre 1 e 4.")
            else:
                print("Opção inválida. Por favor, digite um número da lista de opções.")
                continue
            

        if user_answer_value == question_data['answer']:
            print("Resposta correta!")
            if difficulty == '1':
                score += 100
            elif difficulty == '2':
                score += 500
            else:
                score += 1000
        else:
            print("Resposta incorreta.")
            
        print("\nExplicação:")
        print(question_data["explanation"])
        
        input("\nAperte Enter para continuar...")
        
    clear_terminal()
    print("Quiz concluído!")
    print(f'Parabéns, sua pontuação final é: {score}')
    print("Obrigado por jogar!")

if __name__ == "__main__":
    run_quiz()
