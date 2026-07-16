// Recursive-descent arithmetic expression evaluator
// Grammar:
//   expr   := term (('+' | '-') term)*
//   term   := factor (('*' | '/') factor)*
//   factor := NUMBER | '(' expr ')' | '-' factor

#include <iostream>
#include <string>
#include <cctype>
#include <stdexcept>

class Parser {
public:
    explicit Parser(const std::string& text) : src(text), pos(0) {}

    double parse() {
        double result = parseExpr();
        skipWhitespace();
        if (pos != src.size()) {
            throw std::runtime_error("Unexpected character at position " +
                                      std::to_string(pos));
        }
        return result;
    }

private:
    std::string src;
    size_t pos;

    void skipWhitespace() {
        while (pos < src.size() && std::isspace(src[pos])) pos++;
    }

    char peek() {
        skipWhitespace();
        return pos < src.size() ? src[pos] : '\0';
    }

    char consume() {
        skipWhitespace();
        return pos < src.size() ? src[pos++] : '\0';
    }

    double parseExpr() {
        double value = parseTerm();
        while (true) {
            char c = peek();
            if (c == '+') { consume(); value += parseTerm(); }
            else if (c == '-') { consume(); value -= parseTerm(); }
            else break;
        }
        return value;
    }

    double parseTerm() {
        double value = parseFactor();
        while (true) {
            char c = peek();
            if (c == '*') { consume(); value *= parseFactor(); }
            else if (c == '/') {
                consume();
                double divisor = parseFactor();
                if (divisor == 0) throw std::runtime_error("Division by zero");
                value /= divisor;
            } else break;
        }
        return value;
    }

    double parseFactor() {
        char c = peek();
        if (c == '-') { consume(); return -parseFactor(); }
        if (c == '(') {
            consume();
            double value = parseExpr();
            if (consume() != ')') throw std::runtime_error("Expected ')'");
            return value;
        }
        return parseNumber();
    }

    double parseNumber() {
        skipWhitespace();
        size_t start = pos;
        while (pos < src.size() && (std::isdigit(src[pos]) || src[pos] == '.')) pos++;
        if (start == pos) throw std::runtime_error("Expected number at position " +
                                                     std::to_string(pos));
        return std::stod(src.substr(start, pos - start));
    }
};

int main() {
    std::string expressions[] = {
        "3 + 4 * 2",
        "(1 + 2) * (3 + 4)",
        "10 / (5 - 5)",
        "-3 + 4"
    };

    for (const auto& expr : expressions) {
        try {
            Parser parser(expr);
            std::cout << expr << " = " << parser.parse() << std::endl;
        } catch (const std::exception& e) {
            std::cout << expr << " -> Error: " << e.what() << std::endl;
        }
    }
    return 0;
}
