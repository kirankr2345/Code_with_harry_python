def switch_case():
    match staticmethod:
        case 200:
            return "ok"
        case 404:
            return "not found"
        case 500:
            return "Internal servar problem"
        case _:
            return "unknown error"
        


print(switch_case())