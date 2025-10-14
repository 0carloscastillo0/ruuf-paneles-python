from typing import List, Tuple, Dict
import json
import pulp as p

def calculate_panels(panel_width: int, panel_height: int, 
                    roof_width: int, roof_height: int) -> int:
    
     # Definir el problema de programación lineal
    model = p.LpProblem("Maximize_solar_panels", p.LpMaximize)

    # Variables binarias: posición (i, j) y orientación (0 = normal, 1 = rotada en 90°)
    x = {}
    for i in range(roof_height):
        for j in range(roof_width):
            # Orientación normal (panel_width x panel_height)
            if j + panel_width <= roof_width and i + panel_height <= roof_height:
                x[(i, j, 0)] = p.LpVariable(f"x_{i}_{j}_0", cat=p.LpBinary)
            # Orientación rotada (panel_height x panel_width)
            if j + panel_height <= roof_width and i + panel_width <= roof_height:
                x[(i, j, 1)] = p.LpVariable(f"x_{i}_{j}_1", cat=p.LpBinary)

    # Retornar 0 si no existen variables
    if not x:
        return 0

    # Función objetivo: Maximizar la cantidad de paneles solares en un techo Rectangular
    model += p.lpSum(x.values()), "Total_Solar_Panels"

    # Restricciones: ningún panel del techo puede estar cubierto más de una vez
    for r in range(roof_height):
        for c in range(roof_width):
            covers = []
            for (i, j, rot), var in x.items():
                if rot == 0:  # orientación normal
                    if i <= r < i + panel_height and j <= c < j + panel_width:
                        covers.append(var)
                else:  # orientación rotada
                    if i <= r < i + panel_width and j <= c < j + panel_height:
                        covers.append(var)
            if covers:
                model += p.lpSum(covers) <= 1, f"cover_{r}_{c}"

    # Resolver el modelo
    model.solve(p.PULP_CBC_CMD(msg=False))

    # Retornar número máximo de paneles solares
    return int(p.value(model.objective))
    

def run_tests() -> None:
    with open('test_cases.json', 'r') as f:
        data = json.load(f)
        test_cases: List[Dict[str, int]] = [
            {
                "panel_w": test["panelW"],
                "panel_h": test["panelH"],
                "roof_w": test["roofW"],
                "roof_h": test["roofH"],
                "expected": test["expected"]
            }
            for test in data["testCases"]
        ]
    
    print("Corriendo tests:")
    print("-------------------")
    
    for i, test in enumerate(test_cases, 1):
        result = calculate_panels(
            test["panel_w"], test["panel_h"], 
            test["roof_w"], test["roof_h"]
        )
        passed = result == test["expected"]
        
        print(f"Test {i}:")
        print(f"  Panels: {test['panel_w']}x{test['panel_h']}, "
              f"Roof: {test['roof_w']}x{test['roof_h']}")
        print(f"  Expected: {test['expected']}, Got: {result}")
        print(f"  Status: {'✅ PASSED' if passed else '❌ FAILED'}\n")


def main() -> None:
    print("🐕 Wuuf wuuf wuuf 🐕")
    print("================================\n")
    
    run_tests()


if __name__ == "__main__":
    main()