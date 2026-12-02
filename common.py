import csv
import io
import json
import sys

FIELDS = ["product", "quantity", "price"]


def parse_sales(raw):

    if len(raw) > 100_000:

        raise ValueError("파일은 100kb 이하로 준비하세요")

    try:
        text = raw.decode("utf-8-sig")

        reader = csv.DictReader(io.StringIO(text), strict=True)

        if reader.fieldnames != FIELDS:

            raise ValueError("필수 열 순서: product,quantity,price")

        rows = []

        for number, source in enumerate(reader, 2):

            print(source)

            if len(rows) >= 1000:
                raise ValueError("데이터는 1000행 이하로 준비하세요")

            if set(source) != set(FIELDS) or None in source.values():
                raise ValueError(f"{number}번째 레코드의 열을 확인하세요.")

            product = source["product"].strip()

            if not product or len(product) > 40:
                raise ValueError("상품명은 1~40글자입니다")

            numeric = []

            for name in ["quantity", "price"]:


                #------------------ 문제 2-1번
                value = source[name].strip()

                if not value.isascii() or not value.isdecimal():
                    raise ValueError(f"{name}에는 양의 정수를 입력하세요")

                value = int(value)

                if not 1 <= value <= 1_000_000:
                    raise ValueError(f"{name}는 1~100000 범위 입니다.")
                elif value == int:
                    raise ValueError('("범위 이탈')

                numeric.append(value)

            rows.append(dict(product=product, quantity=numeric[0], price=numeric[1]))

        return rows

    except UnicodeDecodeError as exc:
        raise ValueError("UTF-8 CSV를 사용하세요") from exc

    except csv.Error as exc:
        raise ValueError("CSV 형식을 확인하세요") from exc


def summarize(rows):

    by_product = {}

    for row in rows:

        name = row["product"]

        by_product[name] = by_product.get(name, 0) + row["quantity"] * row["price"]

        return {
            "revenue": sum(by_product.values()),
            "quantity": sum(row["quantity"] for row in rows),
            "by_product": by_product,
        }




# 문제 2-2번
def quote(price, quantity, shipping=3000):
    subtotal = price * quantity
    return subtotal + shipping


is_member = False
total = 45000
if total >= 30000 and is_member:
    message = "무료배송"
else:
    message = "배송비 3000원"

    print(total)
    print(quote(8000, 3, shipping=0))


def sum_values(*args):
    return sum(args)


print(sum_values(5000, 5000, 7000))

# return sum(args)는 args 값 전체합한값을 반환함
# print는 입력값을 반환함

# 문제 3-1
items = [("book", 12000), ("note", 8000), ("pen", 1500), ("bag", 25000), ("cup", 6000)]
print(sorted(items, key=lambda item : item[1], reverse=True))
print(items[0], items[-1], items[:3])

# 문제 3-2
owned_items = {"book", "pen", "book"}
wish_items = {"pen", "bag"}
print(sorted(owned_items & wish_items))
print(sorted(owned_items - wish_items))
print(sorted(owned_items | wish_items))
#set()으로 빈집합을 만들어야 하는 이유는 중복 없는 항목을 만들기위해

# 문제 3-3
args = [2, 3, 0, -1, 1]
totals = [n * 2000 for n in args if n > 0]
report = {str(i + 1): v for i, v in enumerate(totals)}
print(totals)
print(report)
text = json.dumps(report, ensure_ascii=False)
print(json.loads(text)["1"])
print(json.loads(text)["2"])

