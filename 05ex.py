while True:
    try:
        operacion = input("Digite una operacion aritmética (ej \"10 / 2\"): ")
        num1, operador, num2 = operacion.split()
        num1 = float(num1)
        num2 = float(num2)
        match operador:
            case "+":
                print(f"{operacion} = {num1 + num2}")
                break
            case "-":
                print(f"{operacion} = {num1 - num2}")
                break
            case "*":
                print(f"{operacion} = {num1 * num2}")
                break
            case "/":
                print(f"{operacion} = {num1 / num2}")
                break
            case _:
                raise Exception("Operador inválido")
    
    except ZeroDivisionError:
        print("Error: No se puede dividir entre cero.")
    except ValueError:
        print("Error: Esos no son números reales.")
    except Exception as e:
        print("Error:", e)
