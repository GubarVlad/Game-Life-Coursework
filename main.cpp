#define NOMINMAX
#include <SFML/Graphics.hpp>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <memory>
#include <random>
#include <sstream>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

using Cell = std::pair<int,int>;

namespace util {
std::vector<std::string> split(const std::string& s, char sep) {
    std::vector<std::string> parts;
    std::string item;
    std::stringstream ss(s);
    while (std::getline(ss, item, sep)) parts.push_back(item);
    return parts;
}

std::string trim(const std::string& s) {
    size_t a = s.find_first_not_of(" \t\r\n");
    if (a == std::string::npos) return "";
    size_t b = s.find_last_not_of(" \t\r\n");
    return s.substr(a, b - a + 1);
}

std::string lowerAscii(std::string s) {
    for (auto& ch : s)
        if (ch >= 'A' && ch <= 'Z') ch += 32;
    return s;
}

// '|' зарезервирован как разделитель в файле
std::string clean(std::string s) {
    s = trim(s);
    std::replace(s.begin(), s.end(), '|', '/');
    return s;
}

bool fileExists(const std::string& path) {
    std::ifstream f(path);
    return f.good();
}

bool toInt(const std::string& s, int lo, int hi, int& out) {
    try {
        size_t pos = 0;
        int v = std::stoi(trim(s), &pos);
        if (pos != trim(s).size() || v < lo || v > hi) return false;
        out = v;
        return true;
    } catch (...) {
        return false;
    }
}
}

namespace TypeName {
const std::string STILL = "Натюрморт";
const std::string OSC   = "Осциллятор";
const std::string SHIP  = "Космолёт";
const std::string GUN   = "Ружьё";
}

class Library;

// Иерархия фигур
class Figure {
public:
    Figure(const std::string& name, const std::string& author, const std::vector<Cell>& cells)
        : id_(0), cells_(cells) {
        setName(name);
        setAuthor(author);
    }

    Figure(const Figure& other)
        : id_(other.id_), name_(other.name_), author_(other.author_), cells_(other.cells_) {}

    Figure& operator=(const Figure& other) {
        if (this != &other) {
            id_ = other.id_;
            name_ = other.name_;
            author_ = other.author_;
            cells_ = other.cells_;
        }
        return *this;
    }

    virtual ~Figure() = default;

    virtual std::string type() const = 0;
    virtual std::string tag() const = 0;
    virtual std::string details() const = 0;
    virtual std::string extras() const { return ""; }
    virtual std::unique_ptr<Figure> clone() const = 0;

    int id() const { return id_; }
    const std::string& name() const { return name_; }
    const std::string& author() const { return author_; }
    const std::vector<Cell>& cells() const { return cells_; }
    int cellCount() const { return (int)cells_.size(); }

    int width() const {
        int w = 0;
        for (const auto& c : cells_) w = std::max(w, c.first + 1);
        return w;
    }
    int height() const {
        int h = 0;
        for (const auto& c : cells_) h = std::max(h, c.second + 1);
        return h;
    }

    void setName(const std::string& n) {
        name_ = util::clean(n);
        if (name_.empty()) name_ = "Без названия";
    }
    void setAuthor(const std::string& a) {
        author_ = util::clean(a);
        if (author_.empty()) author_ = "-";
    }
    void setCells(const std::vector<Cell>& c) { cells_ = c; }

    std::string serialize() const {
        return tag() + "|" + std::to_string(id_) + "|" + name_ + "|" + author_ + "|" +
               cellsToString() + extras();
    }

    static std::unique_ptr<Figure> deserialize(const std::string& line);

    static std::vector<Cell> parseGrid(const std::vector<std::string>& rows) {
        std::vector<Cell> cells;
        int minX = 1 << 30, minY = 1 << 30;
        for (size_t y = 0; y < rows.size(); ++y)
            for (size_t x = 0; x < rows[y].size(); ++x)
                if (std::string("#Oo*Xx").find(rows[y][x]) != std::string::npos) {
                    cells.push_back({(int)x, (int)y});
                    minX = std::min(minX, (int)x);
                    minY = std::min(minY, (int)y);
                }
        for (auto& c : cells) { c.first -= minX; c.second -= minY; }
        return cells;
    }

    static std::vector<std::string> allTypes() {
        return {TypeName::STILL, TypeName::OSC, TypeName::SHIP, TypeName::GUN};
    }

private:
    friend class Library;

    std::string cellsToString() const {
        std::string s;
        for (size_t i = 0; i < cells_.size(); ++i) {
            if (i) s += ";";
            s += std::to_string(cells_[i].first) + "," + std::to_string(cells_[i].second);
        }
        return s;
    }

    static std::vector<Cell> parseCells(const std::string& s) {
        std::vector<Cell> cells;
        for (const auto& part : util::split(s, ';')) {
            auto xy = util::split(part, ',');
            if (xy.size() == 2) cells.push_back({std::stoi(xy[0]), std::stoi(xy[1])});
        }
        return cells;
    }

    int id_;
    std::string name_;
    std::string author_;
    std::vector<Cell> cells_;
};

std::ostream& operator<<(std::ostream& os, const Figure& f) {
    return os << "#" << f.id() << " [" << f.type() << "] " << f.name()
              << " | автор: " << f.author() << " | клеток: " << f.cellCount()
              << " | " << f.details();
}

class StillLife : public Figure {
public:
    StillLife(const std::string& n, const std::string& a, const std::vector<Cell>& c)
        : Figure(n, a, c) {}
    std::string type() const override { return TypeName::STILL; }
    std::string tag() const override { return "STILL"; }
    std::string details() const override { return "не меняется"; }
    std::unique_ptr<Figure> clone() const override { return std::make_unique<StillLife>(*this); }
};

class Oscillator : public Figure {
public:
    Oscillator(const std::string& n, const std::string& a, const std::vector<Cell>& c, int period)
        : Figure(n, a, c), period_(std::max(2, period)) {}
    std::string type() const override { return TypeName::OSC; }
    std::string tag() const override { return "OSC"; }
    std::string details() const override { return "период " + std::to_string(period_); }
    std::string extras() const override { return "|" + std::to_string(period_); }
    std::unique_ptr<Figure> clone() const override { return std::make_unique<Oscillator>(*this); }
    int period() const { return period_; }

protected:
    int period_;
};

class Gun : public Oscillator {
public:
    Gun(const std::string& n, const std::string& a, const std::vector<Cell>& c, int period = 30)
        : Oscillator(n, a, c, period) {}
    std::string type() const override { return TypeName::GUN; }
    std::string tag() const override { return "GUN"; }
    std::string details() const override { return Oscillator::details() + ", стреляет глайдерами"; }
    std::unique_ptr<Figure> clone() const override { return std::make_unique<Gun>(*this); }
};

class Spaceship : public Figure {
public:
    Spaceship(const std::string& n, const std::string& a, const std::vector<Cell>& c,
              int period, int shift)
        : Figure(n, a, c), period_(std::max(1, period)), shift_(std::max(1, shift)) {}
    std::string type() const override { return TypeName::SHIP; }
    std::string tag() const override { return "SHIP"; }
    std::string details() const override {
        return "период " + std::to_string(period_) + ", смещение " + std::to_string(shift_) +
               " кл. за период";
    }
    std::string extras() const override {
        return "|" + std::to_string(period_) + "|" + std::to_string(shift_);
    }
    std::unique_ptr<Figure> clone() const override { return std::make_unique<Spaceship>(*this); }

private:
    int period_;
    int shift_;
};

std::unique_ptr<Figure> Figure::deserialize(const std::string& line) {
    std::vector<std::string> f = util::split(line, '|');
    if (f.size() < 5) return nullptr;
    try {
        std::vector<Cell> cells = parseCells(f[4]);
        if (cells.empty()) return nullptr;
        std::unique_ptr<Figure> fig;
        if (f[0] == "STILL")
            fig = std::make_unique<StillLife>(f[2], f[3], cells);
        else if (f[0] == "OSC" && f.size() >= 6)
            fig = std::make_unique<Oscillator>(f[2], f[3], cells, std::stoi(f[5]));
        else if (f[0] == "GUN" && f.size() >= 6)
            fig = std::make_unique<Gun>(f[2], f[3], cells, std::stoi(f[5]));
        else if (f[0] == "SHIP" && f.size() >= 7)
            fig = std::make_unique<Spaceship>(f[2], f[3], cells, std::stoi(f[5]), std::stoi(f[6]));
        else
            return nullptr;
        fig->id_ = std::stoi(f[1]);
        return fig;
    } catch (...) {
        return nullptr;
    }
}

// Библиотека фигур
class Library {
public:
    Library() = default;
    Library(Library&&) = default;
    Library& operator=(Library&&) = default;

    Library(const Library& other) : nextId_(other.nextId_) {
        for (const auto& f : other.figures_) figures_.push_back(f->clone());
    }
    Library& operator=(const Library& other) {
        if (this != &other) {
            Library tmp(other);
            figures_.swap(tmp.figures_);
            nextId_ = tmp.nextId_;
        }
        return *this;
    }

    void add(std::unique_ptr<Figure> f) {
        f->id_ = nextId_++;
        figures_.push_back(std::move(f));
    }

    bool remove(int id) {
        auto it = std::remove_if(figures_.begin(), figures_.end(),
                                 [id](const std::unique_ptr<Figure>& f) { return f->id() == id; });
        if (it == figures_.end()) return false;
        figures_.erase(it, figures_.end());
        return true;
    }

    Figure* find(int id) {
        for (auto& f : figures_)
            if (f->id() == id) return f.get();
        return nullptr;
    }
    const Figure* find(int id) const {
        for (const auto& f : figures_)
            if (f->id() == id) return f.get();
        return nullptr;
    }
    std::vector<const Figure*> find(const std::string& text) const {
        std::vector<const Figure*> res;
        std::string q = util::lowerAscii(text);
        for (const auto& f : figures_)
            if (util::lowerAscii(f->name()).find(q) != std::string::npos) res.push_back(f.get());
        return res;
    }

    std::vector<const Figure*> filterByType(const std::string& typeName) const {
        std::vector<const Figure*> res;
        for (const auto& f : figures_)
            if (f->type() == typeName) res.push_back(f.get());
        return res;
    }
    std::vector<const Figure*> filterByAuthor(const std::string& text) const {
        std::vector<const Figure*> res;
        std::string q = util::lowerAscii(text);
        for (const auto& f : figures_)
            if (util::lowerAscii(f->author()).find(q) != std::string::npos) res.push_back(f.get());
        return res;
    }
    std::vector<const Figure*> filterBySize(int minCells, int maxCells) const {
        std::vector<const Figure*> res;
        for (const auto& f : figures_)
            if (f->cellCount() >= minCells && f->cellCount() <= maxCells) res.push_back(f.get());
        return res;
    }

    std::vector<const Figure*> list() const {
        std::vector<const Figure*> res;
        for (const auto& f : figures_) res.push_back(f.get());
        return res;
    }
    const std::vector<std::unique_ptr<Figure>>& all() const { return figures_; }
    size_t size() const { return figures_.size(); }

    bool save(const std::string& path) const {
        std::ofstream out(path);
        if (!out) return false;
        out << "LIFE_LIB_V1\n";
        for (const auto& f : figures_) out << f->serialize() << "\n";
        return out.good();
    }

    bool load(const std::string& path) {
        std::ifstream in(path);
        if (!in) return false;
        std::string line;
        if (!std::getline(in, line) || util::trim(line) != "LIFE_LIB_V1") return false;
        Library fresh;
        int maxId = 0;
        while (std::getline(in, line)) {
            line = util::trim(line);
            if (line.empty()) continue;
            std::unique_ptr<Figure> fig = Figure::deserialize(line);
            if (!fig) return false;
            maxId = std::max(maxId, fig->id());
            fresh.figures_.push_back(std::move(fig));
        }
        fresh.nextId_ = maxId + 1;
        *this = std::move(fresh);
        return true;
    }

    void seedDefaults() {
        add(std::make_unique<StillLife>("Блок", "Конвей", std::vector<Cell>{{0,0},{1,0},{0,1},{1,1}}));
        add(std::make_unique<StillLife>("Улей", "Конвей",
            std::vector<Cell>{{1,0},{2,0},{0,1},{3,1},{1,2},{2,2}}));
        add(std::make_unique<StillLife>("Каравай", "Конвей",
            std::vector<Cell>{{1,0},{2,0},{0,1},{3,1},{1,2},{3,2},{2,3}}));
        add(std::make_unique<Oscillator>("Мигалка", "Конвей",
            std::vector<Cell>{{0,0},{1,0},{2,0}}, 2));
        add(std::make_unique<Oscillator>("Жаба", "Конвей",
            std::vector<Cell>{{1,0},{2,0},{3,0},{0,1},{1,1},{2,1}}, 2));
        add(std::make_unique<Oscillator>("Маяк", "Конвей",
            std::vector<Cell>{{0,0},{1,0},{0,1},{3,2},{2,3},{3,3}}, 2));
        add(std::make_unique<Spaceship>("Глайдер", "Конвей",
            std::vector<Cell>{{1,0},{2,1},{0,2},{1,2},{2,2}}, 4, 1));
        add(std::make_unique<Spaceship>("Лёгкий космолёт", "Конвей",
            std::vector<Cell>{{1,0},{4,0},{0,1},{0,2},{4,2},{0,3},{1,3},{2,3},{3,3}}, 4, 2));
        add(std::make_unique<Gun>("Ружьё Госпера", "Госпер", std::vector<Cell>{
            {0,4},{0,5},{1,4},{1,5},{10,4},{10,5},{10,6},{11,3},{11,7},{12,2},{12,8},
            {13,2},{13,8},{14,5},{15,3},{15,7},{16,4},{16,5},{16,6},{17,5},{20,2},
            {20,3},{20,4},{21,2},{21,3},{21,4},{22,1},{22,5},{24,0},{24,1},{24,5},
            {24,6},{34,2},{34,3},{35,2},{35,3}}, 30));
    }

private:
    std::vector<std::unique_ptr<Figure>> figures_;
    int nextId_ = 1;
};

// Иерархия пользователей
class Account {
public:
    Account(const std::string& login, uint64_t hash) : login_(login), hash_(hash) {}
    virtual ~Account() = default;

    virtual std::string role() const = 0;
    virtual std::string tag() const = 0;
    virtual bool canModify() const = 0;
    virtual bool canManageUsers() const = 0;

    const std::string& login() const { return login_; }
    bool checkPassword(const std::string& password) const { return hash_ == hashPassword(password); }
    std::string serialize() const { return tag() + "|" + login_ + "|" + std::to_string(hash_); }

    static uint64_t hashPassword(const std::string& p) {
        uint64_t h = 1469598103934665603ULL;
        for (unsigned char c : p) {
            h ^= c;
            h *= 1099511628211ULL;
        }
        return h;
    }

    static bool isValidLogin(const std::string& l) {
        if (l.size() < 3 || l.size() > 20) return false;
        for (char c : l)
            if (c == '|' || c == ' ') return false;
        return true;
    }

    static std::unique_ptr<Account> create(const std::string& tag, const std::string& login, uint64_t hash);

    static std::unique_ptr<Account> deserialize(const std::string& line) {
        std::vector<std::string> f = util::split(line, '|');
        if (f.size() != 3) return nullptr;
        try {
            return create(f[0], f[1], std::stoull(f[2]));
        } catch (...) {
            return nullptr;
        }
    }

private:
    std::string login_;
    uint64_t hash_;
};

class Admin : public Account {
public:
    Admin(const std::string& login, uint64_t hash) : Account(login, hash) {}
    std::string role() const override { return "Администратор"; }
    std::string tag() const override { return "ADMIN"; }
    bool canModify() const override { return true; }
    bool canManageUsers() const override { return true; }
};

class RegularUser : public Account {
public:
    RegularUser(const std::string& login, uint64_t hash) : Account(login, hash) {}
    std::string role() const override { return "Пользователь"; }
    std::string tag() const override { return "USER"; }
    bool canModify() const override { return false; }
    bool canManageUsers() const override { return false; }
};

std::unique_ptr<Account> Account::create(const std::string& tag, const std::string& login, uint64_t hash) {
    if (tag == "ADMIN") return std::make_unique<Admin>(login, hash);
    if (tag == "USER")  return std::make_unique<RegularUser>(login, hash);
    return nullptr;
}

class AccountManager {
public:
    bool load(const std::string& path) {
        std::ifstream in(path);
        if (!in) return false;
        std::vector<std::unique_ptr<Account>> loaded;
        std::string line;
        while (std::getline(in, line)) {
            line = util::trim(line);
            if (line.empty()) continue;
            std::unique_ptr<Account> a = Account::deserialize(line);
            if (!a) return false;
            loaded.push_back(std::move(a));
        }
        if (loaded.empty()) return false;
        accounts_ = std::move(loaded);
        return true;
    }

    bool save(const std::string& path) const {
        std::ofstream out(path);
        if (!out) return false;
        for (const auto& a : accounts_) out << a->serialize() << "\n";
        return out.good();
    }

    const Account* authenticate(const std::string& login, const std::string& password) const {
        for (const auto& a : accounts_)
            if (a->login() == login && a->checkPassword(password)) return a.get();
        return nullptr;
    }

    bool add(std::unique_ptr<Account> acc) {
        if (!acc) return false;
        for (const auto& a : accounts_)
            if (a->login() == acc->login()) return false;
        accounts_.push_back(std::move(acc));
        return true;
    }

    bool remove(const std::string& login) {
        auto it = std::remove_if(accounts_.begin(), accounts_.end(),
                                 [&](const std::unique_ptr<Account>& a) { return a->login() == login; });
        if (it == accounts_.end()) return false;
        accounts_.erase(it, accounts_.end());
        return true;
    }

    const std::vector<std::unique_ptr<Account>>& all() const { return accounts_; }

private:
    std::vector<std::unique_ptr<Account>> accounts_;
};

// Отчёты
class Reports {
public:
    static void byType(const Library& lib, std::ostream& out) {
        out << "--- Отчёт 1: фигуры по типам ---\n";
        std::map<std::string, std::pair<int,int>> stat;
        for (const auto& f : lib.all()) {
            auto& s = stat[f->type()];
            s.first++;
            s.second += f->cellCount();
        }
        if (stat.empty()) { out << "Библиотека пуста.\n"; return; }
        for (const auto& s : stat)
            out << s.first << ": " << s.second.first << " шт., в среднем "
                << s.second.second / s.second.first << " клеток\n";
    }

    static void largest(const Library& lib, std::ostream& out, size_t n = 5) {
        out << "--- Отчёт 2: самые большие фигуры ---\n";
        std::vector<const Figure*> v = lib.list();
        std::sort(v.begin(), v.end(), [](const Figure* a, const Figure* b) {
            return a->cellCount() > b->cellCount();
        });
        if (v.empty()) { out << "Библиотека пуста.\n"; return; }
        for (size_t i = 0; i < v.size() && i < n; ++i)
            out << i + 1 << ". " << v[i]->name() << " - " << v[i]->cellCount() << " клеток\n";
    }

    static void byAuthor(const Library& lib, std::ostream& out) {
        out << "--- Отчёт 3: фигуры по авторам ---\n";
        std::map<std::string, int> stat;
        for (const auto& f : lib.all()) stat[f->author()]++;
        if (stat.empty()) { out << "Библиотека пуста.\n"; return; }
        for (const auto& s : stat) out << s.first << ": " << s.second << " шт.\n";
    }

    static void movers(const Library& lib, std::ostream& out) {
        out << "--- Отчёт 4: движущиеся фигуры ---\n";
        bool any = false;
        for (const auto& f : lib.all()) {
            if (const Spaceship* s = dynamic_cast<const Spaceship*>(f.get())) {
                out << s->name() << ": " << s->details() << "\n";
                any = true;
            }
        }
        if (!any) out << "Космолётов в библиотеке нет.\n";
    }

    static void all(const Library& lib, std::ostream& out) {
        byType(lib, out);
        out << "\n";
        largest(lib, out);
        out << "\n";
        byAuthor(lib, out);
        out << "\n";
        movers(lib, out);
    }
};

// Модель игры
class Life {
public:
    Life(int width, int height) : w_(width), h_(height) {}

    void step() {
        std::unordered_map<int,int> neighbours;
        for (const auto& c : alive_) {
            int x = c.first % w_, y = c.first / w_;
            for (int dy = -1; dy <= 1; ++dy)
                for (int dx = -1; dx <= 1; ++dx)
                    if (dx != 0 || dy != 0)
                        neighbours[key(x + dx, y + dy)]++;
        }
        std::unordered_map<int,int> next;
        for (const auto& n : neighbours) {
            auto it = alive_.find(n.first);
            if (it != alive_.end()) {
                if (n.second == 2 || n.second == 3)
                    next[n.first] = it->second + 1;
            } else if (n.second == 3) {
                next[n.first] = 1;
            }
        }
        alive_ = std::move(next);
        ++generation_;
    }

    void randomize(double density = 0.25) {
        clear();
        std::mt19937 gen(std::random_device{}());
        std::uniform_real_distribution<double> dist(0.0, 1.0);
        for (int y = 0; y < h_; ++y)
            for (int x = 0; x < w_; ++x)
                if (dist(gen) < density) alive_[key(x, y)] = 1;
    }

    void clear() { alive_.clear(); generation_ = 0; }

    void setCell(int x, int y, bool alive) {
        if (alive) alive_.emplace(key(x, y), 1);
        else       alive_.erase(key(x, y));
    }

    void addFigure(const Figure& f, int ox, int oy) {
        for (const auto& c : f.cells()) setCell(ox + c.first, oy + c.second, true);
    }

    int generation() const { return generation_; }
    int population() const { return (int)alive_.size(); }
    const std::unordered_map<int,int>& cells() const { return alive_; }

private:
    // Тор: края поля склеены (-1 -> w-1, w -> 0)
    int key(int x, int y) const {
        x = (x % w_ + w_) % w_;
        y = (y % h_ + h_) % h_;
        return y * w_ + x;
    }

    int w_, h_;
    int generation_ = 0;
    std::unordered_map<int,int> alive_;
};

// Общие константы и GUI
namespace {
const int FIELD_W = 120, FIELD_H = 75;
const int CELL = 10;
const int WIN_W = FIELD_W * CELL, WIN_H = FIELD_H * CELL;

const int SPEED_LEVELS = 10;
const float SPEED_DELAYS[SPEED_LEVELS] = {0.5f, 0.35f, 0.25f, 0.18f, 0.12f,
                                          0.08f, 0.05f, 0.03f, 0.015f, 0.008f};

const std::vector<std::string> FONT_PATHS = {
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/Library/Fonts/Arial.ttf",
    "C:/Windows/Fonts/arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"};

const std::vector<std::string> SIM_MENU = {
    "УПРАВЛЕНИЕ",
    "Мышь (левая) - рисовать клетки",
    "Мышь (правая) - стирать",
    "Пробел - пауза / запуск",
    "R - случайное заполнение",
    "C - очистить поле",
    "F - вернуть фигуру на место",
    "S - сетка вкл / выкл",
    "Вверх / Вниз - скорость",
    "H - скрыть / показать меню",
    "Esc - вернуться в библиотеку"};

const sf::Color BG(12, 12, 24);
const sf::Color PANEL(26, 26, 50);
const sf::Color ACCENT(255, 220, 90);
const sf::Color TEXT_COL(235, 235, 245);
const sf::Color MUTED(140, 140, 170);
const sf::Color GOOD(120, 220, 140);
const sf::Color BAD(255, 110, 110);

unsigned int lower(unsigned int c) {
    if (c >= 'A' && c <= 'Z') return c + 32;
    if (c >= 0x410 && c <= 0x42F) return c + 32;
    return c;
}

sf::String toSf(const std::string& s) { return sf::String::fromUtf8(s.begin(), s.end()); }

std::string toStd(const sf::String& s) {
    auto u = s.toUtf8();
    return std::string(u.begin(), u.end());
}

std::string fit(const std::string& s, size_t maxChars) {
    sf::String str = toSf(s);
    if (str.getSize() <= maxChars) return s;
    return toStd(str.substring(0, maxChars - 3)) + "...";
}

void drawText(sf::RenderTarget& target, const sf::Font& font, const std::string& s,
              float x, float y, unsigned size = 16, sf::Color col = TEXT_COL) {
    sf::Text text(toSf(s), font, size);
    text.setFillColor(col);
    text.setPosition(x, y);
    target.draw(text);
}

void drawCentered(sf::RenderTarget& target, const sf::Font& font, const std::string& s,
                  float cx, float y, unsigned size, sf::Color col) {
    sf::Text text(toSf(s), font, size);
    text.setFillColor(col);
    sf::FloatRect b = text.getLocalBounds();
    text.setPosition(cx - b.width / 2.f - b.left, y);
    target.draw(text);
}
}

// Иерархия виджетов
class Widget {
public:
    Widget(float x, float y, float w, float h) : rect_(x, y, w, h) {}
    virtual ~Widget() = default;
    virtual void draw(sf::RenderWindow& win, const sf::Font& font) const = 0;
    virtual void handleEvent(const sf::Event& e) = 0;

protected:
    bool contains(int px, int py) const { return rect_.contains((float)px, (float)py); }
    sf::FloatRect rect_;
};

class Button : public Widget {
public:
    Button(float x, float y, float w, float h, const std::string& label, std::function<void()> onClick)
        : Widget(x, y, w, h), label_(label), onClick_(std::move(onClick)) {}

    void setLabel(const std::string& label) { label_ = label; }

    void draw(sf::RenderWindow& win, const sf::Font& font) const override {
        sf::RectangleShape box(sf::Vector2f(rect_.width, rect_.height));
        box.setPosition(rect_.left, rect_.top);
        box.setFillColor(hover_ ? sf::Color(85, 100, 190) : sf::Color(60, 72, 150));
        win.draw(box);

        sf::Text t(toSf(label_), font, 16);
        t.setFillColor(TEXT_COL);
        sf::FloatRect b = t.getLocalBounds();
        t.setPosition(rect_.left + (rect_.width - b.width) / 2.f - b.left,
                      rect_.top + (rect_.height - b.height) / 2.f - b.top);
        win.draw(t);
    }

    void handleEvent(const sf::Event& e) override {
        if (e.type == sf::Event::MouseMoved) {
            hover_ = contains(e.mouseMove.x, e.mouseMove.y);
        } else if (e.type == sf::Event::MouseButtonPressed &&
                   e.mouseButton.button == sf::Mouse::Left &&
                   contains(e.mouseButton.x, e.mouseButton.y) && onClick_) {
            onClick_();
        }
    }

private:
    std::string label_;
    std::function<void()> onClick_;
    bool hover_ = false;
};

class TextBox : public Widget {
public:
    TextBox(float x, float y, float w, float h, const std::string& placeholder,
            const std::string& initial = "", bool password = false, size_t maxLen = 40)
        : Widget(x, y, w, h), text_(toSf(initial)), placeholder_(placeholder),
          password_(password), maxLen_(maxLen) {}

    std::string text() const { return toStd(text_); }
    void setText(const std::string& s) { text_ = toSf(s); }
    void setFocus(bool f) { focused_ = f; }

    void draw(sf::RenderWindow& win, const sf::Font& font) const override {
        static sf::Clock blink;
        sf::RectangleShape box(sf::Vector2f(rect_.width, rect_.height));
        box.setPosition(rect_.left, rect_.top);
        box.setFillColor(focused_ ? sf::Color(40, 40, 85) : sf::Color(30, 30, 60));
        box.setOutlineThickness(1.f);
        box.setOutlineColor(focused_ ? ACCENT : MUTED);
        win.draw(box);

        float ty = rect_.top + (rect_.height - 20.f) / 2.f;
        if (text_.isEmpty() && !focused_) {
            drawText(win, font, placeholder_, rect_.left + 8, ty, 16, MUTED);
            return;
        }
        sf::String shown = password_ ? sf::String(std::string(text_.getSize(), '*')) : text_;
        if (focused_ && (blink.getElapsedTime().asMilliseconds() / 500) % 2 == 0)
            shown += sf::String("|");
        sf::Text t(shown, font, 16);
        t.setFillColor(TEXT_COL);
        t.setPosition(rect_.left + 8, ty);
        win.draw(t);
    }

    void handleEvent(const sf::Event& e) override {
        if (e.type == sf::Event::MouseButtonPressed && e.mouseButton.button == sf::Mouse::Left) {
            focused_ = contains(e.mouseButton.x, e.mouseButton.y);
        } else if (e.type == sf::Event::TextEntered && focused_) {
            sf::Uint32 c = e.text.unicode;
            if (c == 8 || c == 127) {
                if (text_.getSize() > 0) text_.erase(text_.getSize() - 1);
            } else if (c >= 32 && !(c >= 0xF700 && c <= 0xF8FF) && text_.getSize() < maxLen_) {
                text_ += sf::String(c);
            }
        }
    }

private:
    sf::String text_;
    std::string placeholder_;
    bool password_;
    size_t maxLen_;
    bool focused_ = false;
};

// кно симуляции
class Simulation {
public:
    Simulation(sf::RenderWindow& window, const sf::Font& font, const Figure* start, bool freeMode)
        : window_(window), font_(font), figure_(start), free_(freeMode), life_(FIELD_W, FIELD_H) {
        if (free_) {
            paused_ = true;
            showGrid_ = true;
        }
        placeFigure();
    }

    // true, если пользователь закрыл окно
    bool run() {
        clock_.restart();
        while (window_.isOpen() && running_) {
            handleEvents();
            handleMouse();
            update();
            draw();
            updateTitle();
        }
        return closeRequested_;
    }

private:
    void placeFigure() {
        life_.clear();
        if (figure_) {
            life_.addFigure(*figure_, (FIELD_W - figure_->width()) / 2,
                                      (FIELD_H - figure_->height()) / 2);
        } else if (!free_) {
            life_.randomize();
        }
    }

    void handleEvents() {
        sf::Event e;
        while (window_.pollEvent(e)) {
            if (e.type == sf::Event::Closed) { closeRequested_ = true; running_ = false; }

            if (e.type == sf::Event::KeyPressed) {
                switch (e.key.code) {
                    case sf::Keyboard::Escape: running_ = false; break;
                    case sf::Keyboard::Space:  paused_ = !paused_; break;
                    case sf::Keyboard::Up:
                        speed_ = std::min(SPEED_LEVELS - 1, speed_ + 1);
                        speedShow_ = 1.5f;
                        break;
                    case sf::Keyboard::Down:
                        speed_ = std::max(0, speed_ - 1);
                        speedShow_ = 1.5f;
                        break;
                    default: break;
                }
            }

            if (e.type == sf::Event::TextEntered) {
                switch (lower(e.text.unicode)) {
                    case 'r': case 0x43A: life_.randomize(); break;
                    case 'c': case 0x441: life_.clear(); break;
                    case 'f': case 0x430: if (figure_) placeFigure(); break;
                    case 's': case 0x44B: showGrid_ = !showGrid_; break;
                    case 'h': case 0x440: showMenu_ = !showMenu_; break;
                    default: break;
                }
            }
        }
    }

    void handleMouse() {
        bool left  = sf::Mouse::isButtonPressed(sf::Mouse::Left);
        bool right = sf::Mouse::isButtonPressed(sf::Mouse::Right);
        if (!left && !right) { armed_ = true; return; }
        if (!armed_) return;

        sf::Vector2i p = sf::Mouse::getPosition(window_);
        int x = p.x / CELL, y = p.y / CELL;
        if (p.x >= 0 && p.y >= 0 && x < FIELD_W && y < FIELD_H)
            life_.setCell(x, y, left);
    }

    void update() {
        float dt = clock_.restart().asSeconds();
        timer_ += dt;
        if (speedShow_ > 0.f) speedShow_ -= dt;
        if (!paused_ && timer_ >= SPEED_DELAYS[speed_]) {
            life_.step();
            timer_ = 0.f;
        }
        if (paused_) timer_ = 0.f;
    }

    sf::Color colorForAge(int age) const {
        const int MAX_AGE = 30;
        float t = std::min(age, MAX_AGE) / (float)MAX_AGE;
        float hue = 180.f + t * 150.f;
        float s = age < 3 ? 0.3f : 0.85f;
        float v = 1.f;
        float c = v * s, hp = hue / 60.f;
        float x = c * (1 - std::fabs(std::fmod(hp, 2.f) - 1));
        float r = 0, g = 0, b = 0;
        if      (hp < 1) { r = c; g = x; }
        else if (hp < 2) { r = x; g = c; }
        else if (hp < 3) { g = c; b = x; }
        else if (hp < 4) { g = x; b = c; }
        else if (hp < 5) { r = x; b = c; }
        else             { r = c; b = x; }
        float m = v - c;
        return sf::Color((sf::Uint8)((r + m) * 255),
                         (sf::Uint8)((g + m) * 255),
                         (sf::Uint8)((b + m) * 255));
    }

    void drawGrid() {
        sf::VertexArray lines(sf::Lines);
        sf::Color col(45, 45, 75);
        for (int x = 0; x <= FIELD_W; ++x) {
            lines.append(sf::Vertex({(float)(x * CELL), 0.f}, col));
            lines.append(sf::Vertex({(float)(x * CELL), (float)(FIELD_H * CELL)}, col));
        }
        for (int y = 0; y <= FIELD_H; ++y) {
            lines.append(sf::Vertex({0.f, (float)(y * CELL)}, col));
            lines.append(sf::Vertex({(float)(FIELD_W * CELL), (float)(y * CELL)}, col));
        }
        window_.draw(lines);
    }

    void drawMenu() {
        sf::RectangleShape box(sf::Vector2f(250.f, 12.f + SIM_MENU.size() * 20.f));
        box.setPosition(8.f, 8.f);
        box.setFillColor(sf::Color(0, 0, 0, 170));
        window_.draw(box);

        for (size_t i = 0; i < SIM_MENU.size(); ++i)
            drawText(window_, font_, SIM_MENU[i], 16.f, 12.f + i * 20.f, i == 0 ? 15 : 13,
                     i == 0 ? ACCENT : sf::Color::White);
    }

    void drawSpeed() {
        if (speedShow_ <= 0.f) return;
        float x = WIN_W - 200.f, y = 8.f;
        sf::RectangleShape box(sf::Vector2f(192.f, 58.f));
        box.setPosition(x, y);
        box.setFillColor(sf::Color(0, 0, 0, 170));
        window_.draw(box);
        drawText(window_, font_, "Скорость: " + std::to_string(speed_ + 1) + " / " +
                 std::to_string(SPEED_LEVELS), x + 12, y + 8, 15, ACCENT);
        for (int i = 0; i < SPEED_LEVELS; ++i) {
            sf::RectangleShape seg(sf::Vector2f(14.f, 10.f));
            seg.setPosition(x + 12 + i * 17.f, y + 36);
            seg.setFillColor(i <= speed_ ? ACCENT : sf::Color(70, 70, 100));
            window_.draw(seg);
        }
    }

    void draw() {
        window_.clear(BG);
        if (showGrid_) drawGrid();

        sf::VertexArray quads(sf::Quads);
        for (const auto& c : life_.cells()) {
            float x = (float)((c.first % FIELD_W) * CELL);
            float y = (float)((c.first / FIELD_W) * CELL);
            sf::Color col = colorForAge(c.second);
            float s = CELL - 1;
            quads.append(sf::Vertex({x, y}, col));
            quads.append(sf::Vertex({x + s, y}, col));
            quads.append(sf::Vertex({x + s, y + s}, col));
            quads.append(sf::Vertex({x, y + s}, col));
        }
        window_.draw(quads);

        if (free_ && paused_ && life_.population() == 0)
            drawCentered(window_, font_, "Рисуйте мышью, затем нажмите Пробел, чтобы запустить жизнь",
                         WIN_W / 2.f, WIN_H - 50.f, 20, ACCENT);

        if (showMenu_) drawMenu();
        drawSpeed();
        window_.display();
    }

    void updateTitle() {
        std::string t = "Симуляция | ";
        t += figure_ ? figure_->name() : std::string(free_ ? "свободный режим" : "случайное поле");
        t += " | Поколение: " + std::to_string(life_.generation()) +
             " | Живых: " + std::to_string(life_.population());
        if (paused_) t += " | ПАУЗА";
        window_.setTitle(toSf(t));
    }

    sf::RenderWindow& window_;
    const sf::Font& font_;
    const Figure* figure_;
    bool free_;
    Life life_;
    sf::Clock clock_;
    bool running_ = true;
    bool closeRequested_ = false;
    bool armed_ = false;
    bool showMenu_ = true;
    bool showGrid_ = false;
    bool paused_ = false;
    int speed_ = 5;
    float speedShow_ = 0.f;
    float timer_ = 0.f;
};

// Главное приложение
enum class Mode { Setup, Login, Main, Reports, Form, Users, Confirm };

class GuiApp {
public:
    GuiApp()
        : window_(sf::VideoMode(WIN_W, WIN_H), toSf("Библиотека фигур «Жизнь»"), sf::Style::Close) {
        window_.setFramerateLimit(60);
        for (const auto& path : FONT_PATHS)
            if (font_.loadFromFile(path)) { fontOk_ = true; break; }

        bool usersExist = util::fileExists(USERS_FILE);
        if (!accounts_.load(USERS_FILE)) {
            needSetup_ = true;
            if (usersExist)
                startupNote_ = "Файл users.txt повреждён: создайте администратора заново";
        }
        mode_ = nextMode_ = needSetup_ ? Mode::Setup : Mode::Login;

        bool libExists = util::fileExists(LIB_FILE);
        if (!lib_.load(LIB_FILE)) {
            lib_.seedDefaults();
            if (!libExists) lib_.save(LIB_FILE);
            else libNote_ = "Файл figures.txt повреждён: загружена стандартная библиотека";
        }

        grid_.assign(GRID_H, std::string(GRID_W, '.'));
        refresh();
        build();
    }

    bool ok() const { return fontOk_; }

    void run() {
        while (window_.isOpen()) {
            sf::Event e;
            while (window_.pollEvent(e)) handleEvent(e);
            if (!window_.isOpen()) break;

            if (simRequested_) {
                simRequested_ = false;
                runSimulation();
                if (!window_.isOpen()) break;
            }
            if (needRebuild_ || nextMode_ != mode_) {
                mode_ = nextMode_;
                needRebuild_ = false;
                build();
            }
            update();
            draw();
        }
    }

private:
    using Option = std::pair<std::string, std::function<void()>>;

    static constexpr const char* LIB_FILE = "figures.txt";
    static constexpr const char* USERS_FILE = "users.txt";
    static constexpr const char* REPORT_FILE = "report.txt";

    static constexpr int TABLE_Y = 138, ROW_H = 24, TABLE_ROWS = 19;
    static constexpr int GRID_W = 48, GRID_H = 30, GRID_CELL = 14, GRID_X = 500, GRID_Y = 110;

    // переключение экранов
    void go(Mode m) { nextMode_ = m; status_.clear(); }
    void setStatus(const std::string& s, bool good = true) {
        status_ = s;
        statusColor_ = good ? GOOD : BAD;
    }

    template <class T, class... Args>
    T* add(Args&&... args) {
        auto w = std::make_unique<T>(std::forward<Args>(args)...);
        T* raw = w.get();
        widgets_.push_back(std::move(w));
        return raw;
    }

    void build() {
        widgets_.clear();
        loginBox_ = passBox_ = nameBox_ = authorBox_ = minBox_ = maxBox_ = nullptr;
        formNameBox_ = formAuthorBox_ = periodBox_ = shiftBox_ = nullptr;
        newLoginBox_ = newPassBox_ = nullptr;
        setupLoginBox_ = setupPassBox_ = setupPass2Box_ = nullptr;
        typeBtn_ = formTypeBtn_ = roleBtn_ = nullptr;

        switch (mode_) {
            case Mode::Setup:   buildSetup(); break;
            case Mode::Login:   buildLogin(); break;
            case Mode::Main:    buildMain(); break;
            case Mode::Reports: buildReports(); break;
            case Mode::Form:    buildForm(); break;
            case Mode::Users:   buildUsers(); break;
            case Mode::Confirm: buildConfirm(); break;
        }
    }

    // события
    void handleEvent(const sf::Event& e) {
        if (e.type == sf::Event::Closed) { requestClose(); return; }

        if (e.type == sf::Event::KeyPressed && e.key.code == sf::Keyboard::Return) {
            if (mode_ == Mode::Login) tryLogin();
            else if (mode_ == Mode::Setup) createAdmin();
        }

        if (e.type == sf::Event::MouseWheelScrolled && mode_ == Mode::Main) {
            int maxScroll = std::max(0, (int)visible_.size() - TABLE_ROWS);
            scrollPos_ -= e.mouseWheelScroll.delta * 1.5f;
            scrollPos_ = std::min(std::max(scrollPos_, 0.f), (float)maxScroll);
        }

        if (e.type == sf::Event::MouseButtonPressed && e.mouseButton.button == sf::Mouse::Left)
            handleClick(e.mouseButton.x, e.mouseButton.y);

        for (auto& w : widgets_) w->handleEvent(e);
    }

    int currentScroll() const {
        int maxScroll = std::max(0, (int)visible_.size() - TABLE_ROWS);
        return std::min(std::max((int)scrollPos_, 0), maxScroll);
    }

    void handleClick(int x, int y) {
        if (mode_ == Mode::Main) {
            if (x >= 20 && x < 1180 && y >= TABLE_Y && y < TABLE_Y + TABLE_ROWS * ROW_H) {
                int idx = currentScroll() + (y - TABLE_Y) / ROW_H;
                if (idx < (int)visible_.size()) selectedId_ = visible_[idx]->id();
            }
        } else if (mode_ == Mode::Users) {
            if (x >= 20 && x < 600 && y >= 150) {
                size_t row = (size_t)((y - 150) / 28);
                const auto& all = accounts_.all();
                if (row < all.size()) selectedLogin_ = all[row]->login();
            }
        }
    }

    void requestClose() {
        if (user_ && dirty_) {
            askConfirm("Есть несохранённые изменения", {
                {"Сохранить и выйти", [this] { saveData(); window_.close(); }},
                {"Выйти без сохранения", [this] { window_.close(); }},
                {"Отмена", [this] { go(Mode::Main); }}});
        } else {
            window_.close();
        }
    }

    void askConfirm(const std::string& text, const std::vector<Option>& options) {
        confirmText_ = text;
        confirmOptions_ = options;
        go(Mode::Confirm);
    }

    // первый запуск
    void buildSetup() {
        setupLoginBox_ = add<TextBox>(450, 300, 300, 40, "Логин администратора", "", false, 20);
        setupPassBox_ = add<TextBox>(450, 355, 300, 40, "Пароль (минимум 4 символа)", "", true, 30);
        setupPass2Box_ = add<TextBox>(450, 410, 300, 40, "Повторите пароль", "", true, 30);
        setupLoginBox_->setFocus(true);
        add<Button>(450, 470, 300, 44, "Создать администратора", [this] { createAdmin(); });
    }

    void createAdmin() {
        if (!setupLoginBox_ || !setupPassBox_ || !setupPass2Box_) return;
        std::string login = util::trim(setupLoginBox_->text());
        std::string p1 = setupPassBox_->text(), p2 = setupPass2Box_->text();
        if (!Account::isValidLogin(login)) {
            setStatus("Логин: 3-20 символов, без пробелов", false);
            return;
        }
        if (p1.size() < 4) { setStatus("Пароль слишком короткий", false); return; }
        if (p1 != p2) { setStatus("Пароли не совпадают", false); return; }

        accounts_.add(std::make_unique<Admin>(login, Account::hashPassword(p1)));
        if (!accounts_.save(USERS_FILE)) {
            setStatus("Не удалось сохранить файл users.txt", false);
            return;
        }
        needSetup_ = false;
        startupNote_.clear();
        go(Mode::Login);
        setStatus("Администратор создан. Теперь войдите в систему.");
    }

    // ---------- вход ----------
    void buildLogin() {
        loginBox_ = add<TextBox>(450, 300, 300, 40, "Логин", "", false, 20);
        passBox_ = add<TextBox>(450, 355, 300, 40, "Пароль", "", true, 30);
        loginBox_->setFocus(true);
        add<Button>(450, 415, 300, 44, "Войти", [this] { tryLogin(); });
    }

    void tryLogin() {
        if (!loginBox_ || !passBox_) return;
        user_ = accounts_.authenticate(util::trim(loginBox_->text()), passBox_->text());
        if (user_) {
            refresh();
            go(Mode::Main);
            setStatus("Добро пожаловать, " + user_->login() + "!");
        } else {
            setStatus("Неверный логин или пароль", false);
            passBox_->setText("");
        }
    }

    void logout() {
        user_ = nullptr;
        selectedId_ = 0;
        go(Mode::Login);
    }

    void requestLogout() {
        if (dirty_) {
            askConfirm("Есть несохранённые изменения", {
                {"Сохранить и выйти из аккаунта", [this] { saveData(); logout(); }},
                {"Выйти без сохранения", [this] { discardChanges(); logout(); }},
                {"Отмена", [this] { go(Mode::Main); }}});
        } else {
            logout();
        }
    }

    void discardChanges() {
        if (lib_.load(LIB_FILE)) {
            hasUndo_ = false;
            dirty_ = false;
            refresh();
        }
    }

    // главный экран
    std::string typeFilterLabel() const {
        return "Тип: " + (fType_ < 0 ? std::string("все") : Figure::allTypes()[fType_]);
    }

    void buildMain() {
        nameBox_ = add<TextBox>(20, 62, 230, 34, "Поиск по названию", fName_, false, 24);
        authorBox_ = add<TextBox>(260, 62, 190, 34, "Автор", fAuthor_, false, 20);
        typeBtn_ = add<Button>(460, 62, 190, 34, typeFilterLabel(), [this] {
            int n = (int)Figure::allTypes().size();
            fType_ = (fType_ + 1 >= n) ? -1 : fType_ + 1;
            typeBtn_->setLabel(typeFilterLabel());
        });
        minBox_ = add<TextBox>(660, 62, 80, 34, "Мин.", fMin_, false, 5);
        maxBox_ = add<TextBox>(750, 62, 80, 34, "Макс.", fMax_, false, 5);
        add<Button>(840, 62, 150, 34, "Применить", [this] { applyFilters(); });
        add<Button>(1000, 62, 150, 34, "Сбросить", [this] { resetFilters(); });
        add<Button>(1060, 8, 120, 34, "Выйти", [this] { requestLogout(); });

        auto bx = [](int i) { return 20.f + i * 195.f; };
        const float bw = 185.f;
        add<Button>(bx(0), 630, bw, 40, "Симуляция выбранной", [this] {
            if (!lib_.find(selectedId_)) { setStatus("Выберите фигуру в таблице", false); return; }
            simFigureId_ = selectedId_;
            simMode_ = 0;
            simRequested_ = true;
        });
        add<Button>(bx(1), 630, bw, 40, "Случайная симуляция", [this] {
            simFigureId_ = 0;
            simMode_ = 1;
            simRequested_ = true;
        });
        add<Button>(bx(2), 630, bw, 40, "Свободный режим", [this] {
            simFigureId_ = 0;
            simMode_ = 2;
            simRequested_ = true;
        });
        add<Button>(bx(3), 630, bw, 40, "Отчёты", [this] { openReports(); });
        add<Button>(bx(4), 630, bw, 40, "Сохранить", [this] { saveData(); });
        add<Button>(bx(5), 630, bw, 40, "Загрузить", [this] { loadData(); });

        if (user_ && user_->canModify()) {
            add<Button>(bx(0), 680, bw, 40, "Добавить фигуру", [this] { openAdd(); });
            add<Button>(bx(1), 680, bw, 40, "Изменить", [this] { openEdit(); });
            add<Button>(bx(2), 680, bw, 40, "Удалить", [this] { askDelete(); });
            add<Button>(bx(3), 680, bw, 40, "Отменить изменение", [this] { undo(); });
        }
        if (user_ && user_->canManageUsers())
            add<Button>(bx(4), 680, bw, 40, "Пользователи", [this] { go(Mode::Users); });
    }

    static std::vector<const Figure*> intersect(const std::vector<const Figure*>& a,
                                                const std::vector<const Figure*>& b) {
        std::vector<const Figure*> res;
        for (const Figure* f : a)
            if (std::find(b.begin(), b.end(), f) != b.end()) res.push_back(f);
        return res;
    }

    void refresh() {
        std::vector<const Figure*> res = fName_.empty() ? lib_.list() : lib_.find(fName_);
        if (fType_ >= 0) res = intersect(res, lib_.filterByType(Figure::allTypes()[fType_]));
        if (!fAuthor_.empty()) res = intersect(res, lib_.filterByAuthor(fAuthor_));
        res = intersect(res, lib_.filterBySize(fMinV_, fMaxV_));
        visible_ = res;
        scrollPos_ = 0.f;
    }

    void applyFilters() {
        int lo = 0, hi = 1000000;
        std::string mn = util::trim(minBox_->text()), mx = util::trim(maxBox_->text());
        if (!mn.empty() && !util::toInt(mn, 0, 1000000, lo)) {
            setStatus("Мин.: введите целое число", false);
            return;
        }
        if (!mx.empty() && !util::toInt(mx, 0, 1000000, hi)) {
            setStatus("Макс.: введите целое число", false);
            return;
        }
        fName_ = util::trim(nameBox_->text());
        fAuthor_ = util::trim(authorBox_->text());
        fMin_ = mn;
        fMax_ = mx;
        fMinV_ = lo;
        fMaxV_ = hi;
        refresh();
        setStatus("Найдено фигур: " + std::to_string(visible_.size()));
    }

    void resetFilters() {
        fName_.clear(); fAuthor_.clear(); fMin_.clear(); fMax_.clear();
        fType_ = -1; fMinV_ = 0; fMaxV_ = 1000000;
        nameBox_->setText(""); authorBox_->setText("");
        minBox_->setText(""); maxBox_->setText("");
        typeBtn_->setLabel(typeFilterLabel());
        refresh();
        setStatus("Фильтры сброшены");
    }

    void saveData() {
        if (lib_.save(LIB_FILE)) {
            dirty_ = false;
            setStatus(std::string("Данные сохранены в ") + LIB_FILE);
        } else {
            setStatus("Ошибка записи файла", false);
        }
    }

    void loadData() {
        if (lib_.load(LIB_FILE)) {
            dirty_ = false;
            hasUndo_ = false;
            selectedId_ = 0;
            refresh();
            setStatus("Данные загружены: " + std::to_string(lib_.size()) + " фигур");
        } else {
            setStatus(std::string("Не удалось загрузить ") + LIB_FILE, false);
        }
    }

    void snapshot() {
        undo_ = lib_;
        hasUndo_ = true;
    }

    void undo() {
        if (!hasUndo_) { setStatus("Нечего отменять", false); return; }
        lib_ = undo_;
        hasUndo_ = false;
        dirty_ = true;
        selectedId_ = 0;
        refresh();
        setStatus("Последнее изменение отменено");
    }

    void askDelete() {
        const Figure* f = lib_.find(selectedId_);
        if (!f) { setStatus("Выберите фигуру в таблице", false); return; }
        int id = f->id();
        askConfirm("Удалить фигуру «" + f->name() + "»?", {
            {"Удалить", [this, id] {
                snapshot();
                lib_.remove(id);
                dirty_ = true;
                selectedId_ = 0;
                refresh();
                go(Mode::Main);
                setStatus("Фигура удалена");
            }},
            {"Отмена", [this] { go(Mode::Main); }}});
    }

    void runSimulation() {
        const Figure* fig = (simMode_ == 0 && simFigureId_) ? lib_.find(simFigureId_) : nullptr;
        Simulation sim(window_, font_, fig, simMode_ == 2);
        bool closeRequested = sim.run();
        window_.setTitle(toSf("Библиотека фигур «Жизнь»"));
        if (closeRequested) requestClose();
    }

    // отчёты
    void openReports() {
        std::ostringstream os;
        Reports::all(lib_, os);
        reportText_ = os.str();
        go(Mode::Reports);
    }

    void showReport(int k) {
        std::ostringstream os;
        switch (k) {
            case 0: Reports::all(lib_, os); break;
            case 1: Reports::byType(lib_, os); break;
            case 2: Reports::largest(lib_, os); break;
            case 3: Reports::byAuthor(lib_, os); break;
            default: Reports::movers(lib_, os); break;
        }
        reportText_ = os.str();
    }

    void buildReports() {
        const char* names[5] = {"Все отчёты", "По типам", "Самые большие", "По авторам", "Движущиеся"};
        for (int i = 0; i < 5; ++i)
            add<Button>(20.f + i * 234.f, 70, 224, 40, names[i], [this, i] { showReport(i); });
        add<Button>(20, 680, 300, 44, std::string("Сохранить в ") + REPORT_FILE, [this] {
            std::ofstream out(REPORT_FILE);
            if (!out) { setStatus("Не удалось создать файл", false); return; }
            Reports::all(lib_, out);
            setStatus(std::string("Отчёты сохранены в ") + REPORT_FILE);
        });
        add<Button>(340, 680, 200, 44, "Назад", [this] { go(Mode::Main); });
    }

    // форма добавления и редактирования
    void clearGrid() { grid_.assign(GRID_H, std::string(GRID_W, '.')); }

    void openAdd() {
        editId_ = 0;
        formType_ = 0;
        formName_.clear();
        formAuthor_.clear();
        formPeriod_ = "2";
        formShift_ = "1";
        clearGrid();
        go(Mode::Form);
    }

    void openEdit() {
        Figure* f = lib_.find(selectedId_);
        if (!f) { setStatus("Выберите фигуру в таблице", false); return; }
        if (f->width() > GRID_W || f->height() > GRID_H) {
            setStatus("Фигура слишком большая для редактора клеток", false);
            return;
        }
        editId_ = f->id();
        formName_ = f->name();
        formAuthor_ = f->author();
        clearGrid();
        for (const auto& c : f->cells()) grid_[c.second][c.first] = '#';
        go(Mode::Form);
    }

    std::string formTypeLabel() const {
        return "Тип: " + Figure::allTypes()[formType_] + "  (нажмите, чтобы сменить)";
    }

    void buildForm() {
        formNameBox_ = add<TextBox>(30, 140, 440, 36, "Название фигуры", formName_, false, 36);
        formAuthorBox_ = add<TextBox>(30, 215, 440, 36, "Автор", formAuthor_, false, 36);
        if (editId_ == 0) {
            formTypeBtn_ = add<Button>(30, 290, 440, 36, formTypeLabel(), [this] {
                formType_ = (formType_ + 1) % 4;
                formTypeBtn_->setLabel(formTypeLabel());
            });
            periodBox_ = add<TextBox>(30, 365, 440, 36, "Период (осциллятор, космолёт, ружьё)",
                                      formPeriod_, false, 4);
            shiftBox_ = add<TextBox>(30, 440, 440, 36, "Смещение за период (только космолёт)",
                                     formShift_, false, 3);
        }
        add<Button>(30, 650, 200, 44, "Сохранить", [this] { saveForm(); });
        add<Button>(250, 650, 220, 44, "Очистить клетки", [this] { clearGrid(); });
        add<Button>(490, 650, 200, 44, "Отмена", [this] { go(Mode::Main); });
    }

    void saveForm() {
        std::string name = util::trim(formNameBox_->text());
        if (name.empty()) { setStatus("Введите название фигуры", false); return; }
        std::string author = formAuthorBox_->text();
        std::vector<Cell> cells = Figure::parseGrid(grid_);
        if (cells.empty()) { setStatus("Нарисуйте фигуру на сетке справа", false); return; }

        if (editId_ == 0) {
            int type = formType_, period = 2, shift = 1;
            if (type != 0) {
                int lo = (type == 2) ? 1 : 2, hi = (type == 3) ? 200 : 100;
                if (!util::toInt(periodBox_->text(), lo, hi, period)) {
                    setStatus("Период: число от " + std::to_string(lo) + " до " + std::to_string(hi), false);
                    return;
                }
            }
            if (type == 2 && !util::toInt(shiftBox_->text(), 1, 50, shift)) {
                setStatus("Смещение: число от 1 до 50", false);
                return;
            }

            std::unique_ptr<Figure> f;
            if (type == 0)      f = std::make_unique<StillLife>(name, author, cells);
            else if (type == 1) f = std::make_unique<Oscillator>(name, author, cells, period);
            else if (type == 2) f = std::make_unique<Spaceship>(name, author, cells, period, shift);
            else                f = std::make_unique<Gun>(name, author, cells, period);

            snapshot();
            lib_.add(std::move(f));
            selectedId_ = lib_.all().back()->id();
            dirty_ = true;
            refresh();
            go(Mode::Main);
            setStatus("Фигура добавлена");
        } else {
            Figure* f = lib_.find(editId_);
            if (!f) { setStatus("Фигура не найдена", false); return; }
            snapshot();
            f->setName(name);
            f->setAuthor(author);
            f->setCells(cells);
            dirty_ = true;
            refresh();
            go(Mode::Main);
            setStatus("Изменения применены");
        }
    }

    // пользователи
    std::string roleLabel() const {
        return std::string("Роль: ") + (newRole_ == 1 ? "Администратор" : "Пользователь") +
               "  (нажмите)";
    }

    void buildUsers() {
        newLoginBox_ = add<TextBox>(640, 150, 300, 36, "Логин (3-20 символов)", "", false, 20);
        newPassBox_ = add<TextBox>(640, 200, 300, 36, "Пароль (минимум 4 символа)", "", true, 30);
        roleBtn_ = add<Button>(640, 250, 300, 36, roleLabel(), [this] {
            newRole_ = (newRole_ == 1) ? 2 : 1;
            roleBtn_->setLabel(roleLabel());
        });
        add<Button>(640, 300, 300, 40, "Добавить пользователя", [this] { addUser(); });
        add<Button>(640, 350, 300, 40, "Удалить выбранного", [this] { deleteUser(); });
        add<Button>(640, 680, 300, 44, "Назад", [this] { go(Mode::Main); });
    }

    void addUser() {
        std::string login = util::trim(newLoginBox_->text());
        std::string pass = newPassBox_->text();
        if (!Account::isValidLogin(login)) {
            setStatus("Логин: 3-20 символов, без пробелов", false);
            return;
        }
        if (pass.size() < 4) { setStatus("Пароль слишком короткий", false); return; }
        auto acc = Account::create(newRole_ == 1 ? "ADMIN" : "USER", login, Account::hashPassword(pass));
        if (accounts_.add(std::move(acc))) {
            accounts_.save(USERS_FILE);
            newLoginBox_->setText("");
            newPassBox_->setText("");
            setStatus("Пользователь добавлен");
        } else {
            setStatus("Такой логин уже существует", false);
        }
    }

    void deleteUser() {
        if (selectedLogin_.empty()) { setStatus("Выберите пользователя в списке", false); return; }
        if (user_ && selectedLogin_ == user_->login()) {
            setStatus("Нельзя удалить самого себя", false);
            return;
        }
        if (accounts_.remove(selectedLogin_)) {
            accounts_.save(USERS_FILE);
            selectedLogin_.clear();
            setStatus("Пользователь удалён");
        }
    }

    // подтверждение
    void buildConfirm() {
        for (size_t i = 0; i < confirmOptions_.size(); ++i)
            add<Button>(400, 360.f + i * 60.f, 400, 48, confirmOptions_[i].first, [this, i] {
                auto fn = confirmOptions_[i].second;
                fn();
            });
    }

    // обновлени
    void update() {
        if (mode_ != Mode::Form || !window_.hasFocus()) return;
        bool left  = sf::Mouse::isButtonPressed(sf::Mouse::Left);
        bool right = sf::Mouse::isButtonPressed(sf::Mouse::Right);
        if (!left && !right) return;
        sf::Vector2i p = sf::Mouse::getPosition(window_);
        if (p.x < GRID_X || p.y < GRID_Y) return;
        int gx = (p.x - GRID_X) / GRID_CELL, gy = (p.y - GRID_Y) / GRID_CELL;
        if (gx < GRID_W && gy < GRID_H) grid_[gy][gx] = left ? '#' : '.';
    }

    void drawHeader(const std::string& title) {
        sf::RectangleShape bar(sf::Vector2f((float)WIN_W, 50.f));
        bar.setFillColor(sf::Color(20, 20, 44));
        window_.draw(bar);
        drawText(window_, font_, title, 20, 11, 24, ACCENT);
        if (user_) {
            std::string info = user_->login() + " (" + user_->role() + ")";
            sf::Text t(toSf(info), font_, 15);
            float w = t.getLocalBounds().width;
            drawText(window_, font_, info, (mode_ == Mode::Main ? 1040.f : 1180.f) - w, 15, 15, MUTED);
        }
    }

    void drawStatus(float x, float y) {
        if (!status_.empty()) drawText(window_, font_, status_, x, y, 15, statusColor_);
    }

    void draw() {
        window_.clear(BG);
        switch (mode_) {
            case Mode::Setup:   drawSetup(); break;
            case Mode::Login:   drawLogin(); break;
            case Mode::Main:    drawMain(); break;
            case Mode::Reports: drawReports(); break;
            case Mode::Form:    drawForm(); break;
            case Mode::Users:   drawUsers(); break;
            case Mode::Confirm: drawConfirm(); break;
        }
        for (auto& w : widgets_) w->draw(window_, font_);
        window_.display();
    }

    void drawSetup() {
        drawCentered(window_, font_, "Первый запуск", WIN_W / 2.f, 150, 36, ACCENT);
        drawCentered(window_, font_, "Создайте администратора", WIN_W / 2.f, 215, 24, TEXT_COL);
        drawCentered(window_, font_, "Эти данные понадобятся для входа в программу", WIN_W / 2.f, 255, 15, MUTED);
        if (!status_.empty())
            drawCentered(window_, font_, status_, WIN_W / 2.f, 540, 16, statusColor_);
        if (!startupNote_.empty())
            drawCentered(window_, font_, startupNote_, WIN_W / 2.f, 600, 14, BAD);
    }

    void drawLogin() {
        drawCentered(window_, font_, "Библиотека фигур игры «Жизнь»", WIN_W / 2.f, 170, 36, ACCENT);
        drawCentered(window_, font_, "Вход в систему", WIN_W / 2.f, 240, 20, MUTED);
        if (!status_.empty())
            drawCentered(window_, font_, status_, WIN_W / 2.f, 475, 16, statusColor_);
        if (!libNote_.empty())
            drawCentered(window_, font_, libNote_, WIN_W / 2.f, 620, 14, BAD);
    }

    void drawMain() {
        drawHeader("Библиотека фигур «Жизнь»");

        sf::RectangleShape hdr(sf::Vector2f(1160.f, 24.f));
        hdr.setPosition(20, 112);
        hdr.setFillColor(sf::Color(40, 45, 90));
        window_.draw(hdr);
        drawText(window_, font_, "ID", 30, 115, 14, ACCENT);
        drawText(window_, font_, "Тип", 90, 115, 14, ACCENT);
        drawText(window_, font_, "Название", 240, 115, 14, ACCENT);
        drawText(window_, font_, "Автор", 520, 115, 14, ACCENT);
        drawText(window_, font_, "Клеток", 700, 115, 14, ACCENT);
        drawText(window_, font_, "Параметры", 790, 115, 14, ACCENT);

        int first = currentScroll();
        for (int i = 0; i < TABLE_ROWS; ++i) {
            int idx = first + i;
            if (idx >= (int)visible_.size()) break;
            const Figure* f = visible_[idx];
            float y = (float)(TABLE_Y + i * ROW_H);

            sf::RectangleShape row(sf::Vector2f(1160.f, (float)ROW_H));
            row.setPosition(20, y);
            if (f->id() == selectedId_) row.setFillColor(sf::Color(60, 72, 150));
            else row.setFillColor(i % 2 ? sf::Color(20, 20, 40) : sf::Color(16, 16, 32));
            window_.draw(row);

            drawText(window_, font_, std::to_string(f->id()), 30, y + 3, 15);
            drawText(window_, font_, f->type(), 90, y + 3, 15);
            drawText(window_, font_, fit(f->name(), 30), 240, y + 3, 15);
            drawText(window_, font_, fit(f->author(), 20), 520, y + 3, 15);
            drawText(window_, font_, std::to_string(f->cellCount()), 700, y + 3, 15);
            drawText(window_, font_, fit(f->details(), 40), 790, y + 3, 15);
        }

        if ((int)visible_.size() > TABLE_ROWS) {
            float total = (float)visible_.size();
            float h = TABLE_ROWS * ROW_H * (TABLE_ROWS / total);
            float y = TABLE_Y + (TABLE_ROWS * ROW_H) * (first / total);
            sf::RectangleShape bar(sf::Vector2f(6.f, h));
            bar.setPosition(1186, y);
            bar.setFillColor(MUTED);
            window_.draw(bar);
        }
        if (visible_.empty()) drawText(window_, font_, "Ничего не найдено", 30, 150, 16, MUTED);

        drawStatus(20, 602);
        drawText(window_, font_,
                 "Показано: " + std::to_string(visible_.size()) + " из " + std::to_string(lib_.size()) +
                 (dirty_ ? "   (есть несохранённые изменения)" : ""),
                 780, 602, 14, MUTED);
    }

    void drawReports() {
        drawHeader("Отчёты");
        sf::RectangleShape panel(sf::Vector2f(1160.f, 540.f));
        panel.setPosition(20, 125);
        panel.setFillColor(PANEL);
        window_.draw(panel);
        drawText(window_, font_, reportText_, 36, 138, 17);
        drawStatus(560, 692);
    }

    void drawForm() {
        drawHeader(editId_ == 0 ? "Новая фигура" : "Редактирование фигуры #" + std::to_string(editId_));
        drawText(window_, font_, "Название:", 30, 116, 14, MUTED);
        drawText(window_, font_, "Автор:", 30, 191, 14, MUTED);
        if (editId_ == 0) {
            drawText(window_, font_, "Тип фигуры:", 30, 266, 14, MUTED);
            drawText(window_, font_, "Период:", 30, 341, 14, MUTED);
            drawText(window_, font_, "Смещение:", 30, 416, 14, MUTED);
            drawText(window_, font_, "Для натюрморта период и смещение не нужны.", 30, 490, 13, MUTED);
            drawText(window_, font_, "Ружьё Госпера имеет период 30.", 30, 512, 13, MUTED);
        } else {
            drawText(window_, font_, "Тип фигуры не меняется. Можно изменить", 30, 290, 14, MUTED);
            drawText(window_, font_, "название, автора и клетки.", 30, 312, 14, MUTED);
        }

        sf::RectangleShape bg(sf::Vector2f((float)(GRID_W * GRID_CELL), (float)(GRID_H * GRID_CELL)));
        bg.setPosition((float)GRID_X, (float)GRID_Y);
        bg.setFillColor(sf::Color(18, 18, 36));
        window_.draw(bg);

        sf::VertexArray quads(sf::Quads);
        sf::Color alive(120, 200, 255);
        for (int y = 0; y < GRID_H; ++y)
            for (int x = 0; x < GRID_W; ++x)
                if (grid_[y][x] == '#') {
                    float px = (float)(GRID_X + x * GRID_CELL), py = (float)(GRID_Y + y * GRID_CELL);
                    float s = GRID_CELL - 1;
                    quads.append(sf::Vertex({px, py}, alive));
                    quads.append(sf::Vertex({px + s, py}, alive));
                    quads.append(sf::Vertex({px + s, py + s}, alive));
                    quads.append(sf::Vertex({px, py + s}, alive));
                }
        window_.draw(quads);

        sf::VertexArray lines(sf::Lines);
        sf::Color lc(40, 40, 70);
        for (int x = 0; x <= GRID_W; ++x) {
            lines.append(sf::Vertex({(float)(GRID_X + x * GRID_CELL), (float)GRID_Y}, lc));
            lines.append(sf::Vertex({(float)(GRID_X + x * GRID_CELL), (float)(GRID_Y + GRID_H * GRID_CELL)}, lc));
        }
        for (int y = 0; y <= GRID_H; ++y) {
            lines.append(sf::Vertex({(float)GRID_X, (float)(GRID_Y + y * GRID_CELL)}, lc));
            lines.append(sf::Vertex({(float)(GRID_X + GRID_W * GRID_CELL), (float)(GRID_Y + y * GRID_CELL)}, lc));
        }
        window_.draw(lines);

        drawText(window_, font_, "ЛКМ - поставить клетку, ПКМ - стереть", (float)GRID_X,
                 (float)(GRID_Y + GRID_H * GRID_CELL + 8), 14, MUTED);
        drawStatus(30, 600);
    }

    void drawUsers() {
        drawHeader("Управление пользователями");
        drawText(window_, font_, "Список пользователей (нажмите, чтобы выбрать):", 20, 115, 15, MUTED);
        const auto& all = accounts_.all();
        for (size_t i = 0; i < all.size(); ++i) {
            float y = 150.f + i * 28.f;
            sf::RectangleShape row(sf::Vector2f(580.f, 26.f));
            row.setPosition(20, y);
            row.setFillColor(all[i]->login() == selectedLogin_ ? sf::Color(60, 72, 150)
                                                               : sf::Color(20, 20, 40));
            window_.draw(row);
            drawText(window_, font_, all[i]->login() + "  -  " + all[i]->role(), 30, y + 3, 15);
        }
        drawText(window_, font_, "Новый пользователь:", 640, 120, 15, MUTED);
        drawStatus(640, 410);
    }

    void drawConfirm() {
        drawHeader("Подтверждение");
        drawCentered(window_, font_, confirmText_, WIN_W / 2.f, 280, 24, TEXT_COL);
    }

    // данные
    sf::RenderWindow window_;
    sf::Font font_;
    bool fontOk_ = false;

    Library lib_;
    Library undo_;
    AccountManager accounts_;
    const Account* user_ = nullptr;
    bool hasUndo_ = false;
    bool dirty_ = false;
    bool needSetup_ = false;
    std::string startupNote_;
    std::string libNote_;

    Mode mode_ = Mode::Login;
    Mode nextMode_ = Mode::Login;
    bool needRebuild_ = false;
    bool simRequested_ = false;
    int simFigureId_ = 0;
    int simMode_ = 0;
    std::vector<std::unique_ptr<Widget>> widgets_;
    std::string status_;
    sf::Color statusColor_ = GOOD;

    TextBox *setupLoginBox_ = nullptr, *setupPassBox_ = nullptr, *setupPass2Box_ = nullptr;
    TextBox *loginBox_ = nullptr, *passBox_ = nullptr;

    std::vector<const Figure*> visible_;
    int selectedId_ = 0;
    float scrollPos_ = 0.f;
    std::string fName_, fAuthor_, fMin_, fMax_;
    int fType_ = -1, fMinV_ = 0, fMaxV_ = 1000000;
    TextBox *nameBox_ = nullptr, *authorBox_ = nullptr, *minBox_ = nullptr, *maxBox_ = nullptr;
    Button* typeBtn_ = nullptr;

    std::string reportText_;

    int editId_ = 0;
    int formType_ = 0;
    std::string formName_, formAuthor_, formPeriod_ = "2", formShift_ = "1";
    std::vector<std::string> grid_;
    TextBox *formNameBox_ = nullptr, *formAuthorBox_ = nullptr, *periodBox_ = nullptr, *shiftBox_ = nullptr;
    Button* formTypeBtn_ = nullptr;

    std::string selectedLogin_;
    int newRole_ = 2;
    TextBox *newLoginBox_ = nullptr, *newPassBox_ = nullptr;
    Button* roleBtn_ = nullptr;

    std::string confirmText_;
    std::vector<Option> confirmOptions_;
};

int main() {
    GuiApp app;
    if (!app.ok()) {
        std::cerr << "Не найден шрифт (Arial или DejaVu Sans). Положите arial.ttf в системную папку шрифтов.\n";
        return 1;
    }
    app.run();
    return 0;
}