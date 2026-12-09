#include "project_core.hpp"
#include <array>
#include <chrono>
#include <iomanip>
#include <numeric>
#include <stdexcept>

constexpr int width=120, height=75, area=width*height;
using Board=std::array<int,area>;
struct BoolBoard {
    bool cells[height][width]{};
};

BoolBoard boolStep(const BoolBoard& board) {
    BoolBoard next;
    for(int y=0;y<height;++y) for(int x=0;x<width;++x) {
        int count=0;
        for(int dy=-1;dy<=1;++dy) for(int dx=-1;dx<=1;++dx) {
            if(dx==0 && dy==0) continue;
            const int iy=(y+dy+height)%height;
            const int ix=(x+dx+width)%width;
            count+=board.cells[iy][ix];
        }
        next.cells[y][x]=count==3 || (count==2 && board.cells[y][x]);
    }
    return next;
}

Board reconstructAges(const BoolBoard& next, const Board& previous) {
    Board ages{};
    for(int i=0;i<area;++i) {
        if(next.cells[i/width][i%width]) ages[i]=previous[i]+1;
    }
    return ages;
}

using Clock=std::chrono::steady_clock;

Board denseStep(const Board& board) {
    Board next{};
    for(int y=0;y<height;++y) for(int x=0;x<width;++x) {
        int count=0;
        for(int dy=-1;dy<=1;++dy) for(int dx=-1;dx<=1;++dx) {
            if(dx==0 && dy==0) continue;
            const int ix=(x+dx+width)%width, iy=(y+dy+height)%height;
            count += board[iy*width+ix]>0;
        }
        const int at=y*width+x;
        if(count==3 || (count==2 && board[at]>0)) next[at]=board[at]+1;
    }
    return next;
}

bool agrees(const Life& life,const Board& board) {
    int count=0;
    for(int i=0;i<area;++i) if(board[i]) {
        const auto it=life.cells().find(i);
        if(it==life.cells().end() || it->second!=board[i]) return false;
        ++count;
    }
    return life.population()==count;
}

Board fixture(const std::vector<Cell>& cells,int ox=0,int oy=0,int age=1) {
    Board board{};
    for(const auto& [x,y]:cells) board[((y+oy+height)%height)*width+(x+ox+width)%width]=age;
    return board;
}

void check(const char* name,bool pass) {
    std::cout<<"test\t"<<name<<'\t'<<pass<<'\n';
}

void functional(const std::string& temp) {
    Library catalog;
    catalog.seedDefaults();
    const auto& block=*catalog.find(1);
    const auto& blinker=*catalog.find(4);
    const auto& glider=*catalog.find(7);
    Life life(width,height);
    life.addFigure(block,10,10);
    for(int i=0;i<1000;++i) life.step();
    check("Блок: форма и возраст после 1000 шагов",agrees(life,fixture(block.cells(),10,10,1001)));
    life.clear();
    life.addFigure(blinker,10,10);
    life.step();
    const bool vertical=life.population()==3 && life.cells().count(9*width+11) && life.cells().count(11*width+11);
    life.step();
    check("Мигалка: период 2",vertical && life.population()==3 && life.cells().count(10*width+10) && life.cells().count(10*width+12));
    life.clear();
    life.addFigure(glider,117,37);
    bool pass=true;
    std::cout<<"frame\t0";
    for(const auto& [key,age]:life.cells()) std::cout<<'\t'<<key<<':'<<age;
    std::cout<<'\n';
    for(int step=1;step<=12;++step) {
        life.step();
        if(step%4!=0) continue;
        const auto expected=fixture(glider.cells(),117+step/4,37+step/4);
        pass=pass && life.population()==5;
        for(const auto& [key,age]:life.cells()) pass=pass && expected[key]>0;
        std::cout<<"frame\t"<<step;
        for(const auto& [key,age]:life.cells()) std::cout<<'\t'<<key<<':'<<age;
        std::cout<<'\n';
    }
    check("Глайдер: 5 клеток и сдвиг через шов",pass);
    check("Поиск по названию и фильтры каталога",
          catalog.find(std::string("Миг")).size()==1 && catalog.filterByType(TypeName::SHIP).size()==2
          && catalog.filterByAuthor("Госпер").size()==1 && catalog.filterBySize(4,4).size()==1);
    Library copy=catalog;
    copy.find(1)->setName("Проверка");
    const bool changed=copy.find(1)->name()=="Проверка" && catalog.find(1)->name()=="Блок";
    const bool removed=copy.remove(1) && copy.find(1)==nullptr;
    check("Редактирование, удаление и независимость копии",changed && removed);
    catalog.add(std::make_unique<StillLife>("Тест", "Автор", std::vector<Cell>{{0,0}}));
    Library reopened;
    check("Добавление, сохранение и повторная загрузка каталога",
          catalog.save(temp+"/figures.txt") && reopened.load(temp+"/figures.txt") && reopened.size()==10
          && reopened.find(10)->serialize()==catalog.find(10)->serialize());
    AccountManager accounts;
    accounts.add(Account::create("ADMIN","test-admin",Account::hashPassword("fixture")));
    accounts.add(Account::create("USER","test-user",Account::hashPassword("fixture")));
    AccountManager loaded;
    const bool accountLoaded=accounts.save(temp+"/users.txt") && loaded.load(temp+"/users.txt");
    const auto* admin=loaded.authenticate("test-admin","fixture");
    const auto* user=loaded.authenticate("test-user","fixture");
    check("Загрузка учётных записей и права двух ролей",
          accountLoaded && admin && user && admin->canModify() && admin->canManageUsers()
          && !user->canModify() && !user->canManageUsers());
    check("Неверный пароль и недопустимый логин",
          !loaded.authenticate("test-user","wrong") && !Account::isValidLogin("a b")
          && !Account::isValidLogin("a|b"));
    std::ostringstream stream;
    Reports::all(catalog,stream);
    const std::string reports=stream.str();
    check("Четыре отчёта каталога",
          reports.find("Отчёт 1")!=std::string::npos && reports.find("Отчёт 2")!=std::string::npos
          && reports.find("Отчёт 3")!=std::string::npos && reports.find("Отчёт 4")!=std::string::npos);
}

std::vector<Cell> namedPattern(const Library& catalog, int count) {
    std::vector<Cell> cells;
    const auto append = [&](int id, int ox, int oy) {
        for(const auto& [x,y]:catalog.find(id)->cells()) cells.emplace_back(x+ox,y+oy);
    };
    if(count==100) {
        for(int i=0;i<30;++i) append(4,6*(i%20),12+6*(i/20));
        for(int i=0;i<2;++i) append(7,6*i,30);
    } else if(count==50 || count==250 || count==500) {
        if(count==250) {
            append(9,0,0);
            append(1,42,0);
        }
        const int gliders=(count-static_cast<int>(cells.size()))/5;
        for(int i=0;i<gliders;++i) append(7,6*(i%20),12+6*(i/20));
    }
    return cells;
}

void benchmark(int rounds, const std::string& layout, bool booleanMatrix) {
    Library catalog;
    catalog.seedDefaults();
    std::mt19937 rng(1729);
    std::array<int,area> positions{};
    std::cout<<std::fixed<<std::setprecision(6);
    for(const int count:{50,100,250,500,1000,2000,4000,6000}) {
        int pool=area;
        std::iota(positions.begin(),positions.end(),0);
        const auto pattern=layout=="patterns" ? namedPattern(catalog,count) : std::vector<Cell>{};
        if(layout=="clustered" || (layout=="patterns" && pattern.empty())) {
            const int side=static_cast<int>(std::ceil(std::sqrt(2.0*count)));
            const int columns=std::min(side,width);
            const int rows=std::min(height,(count*2+columns-1)/columns);
            pool=columns*rows;
            const int ox=(width-columns)/2, oy=(height-rows)/2;
            for(int i=0;i<pool;++i) positions[i]=(oy+i/columns)*width+ox+i%columns;
        }
        double sparseMs=0,denseMs=0;
        bool identical=true;
        for(int sample=-20;sample<rounds;++sample) {
            Life sparse(width,height);
            Board dense{}, denseNext{};
            BoolBoard boolean, booleanNext;
            const int ox=pattern.empty() ? 0 : std::uniform_int_distribution<int>(0,width-1)(rng);
            const int oy=pattern.empty() ? 0 : std::uniform_int_distribution<int>(0,height-1)(rng);
            const auto addCell=[&](int at) {
                dense[at]=1;
                if(booleanMatrix) boolean.cells[at/width][at%width]=true;
                sparse.setCell(at%width,at/width,true);
            };
            if(!pattern.empty()) {
                for(const auto& [x,y]:pattern) addCell(((y+oy)%height)*width+(x+ox)%width);
            } else for(int i=0;i<count;++i) {
                const int other=std::uniform_int_distribution<int>(i,pool-1)(rng);
                std::swap(positions[i],positions[other]);
                const int at=positions[i];
                addCell(at);
            }
            if(sparse.population()!=count) throw std::logic_error("Unexpected initial population");
            auto measure=[](auto&& run) {
                const auto start=Clock::now();
                run();
                return std::chrono::duration<double,std::milli>(Clock::now()-start).count();
            };
            auto matrixStep=[&] {
                if(booleanMatrix) booleanNext=boolStep(boolean);
                else denseNext=denseStep(dense);
            };
            double first,second;
            if(sample%2==0) {
                first=measure([&]{sparse.step();});
                second=measure(matrixStep);
            } else {
                second=measure(matrixStep);
                first=measure([&]{sparse.step();});
            }
            if(booleanMatrix) denseNext=reconstructAges(booleanNext,dense);
            identical=agrees(sparse,denseNext) && identical;
            if(sample>=0) { sparseMs+=first; denseMs+=second; }
        }
        std::cout<<"bench\t"<<count<<'\t'<<sparseMs/rounds<<'\t'<<denseMs/rounds<<'\t'<<identical<<'\n';
    }
}

int main(int argc,char** argv) {
    if(argc!=5) return 2;
    const int rounds=std::stoi(argv[2]);
    if(rounds<1) return 2;
    functional(argv[1]);
    benchmark(rounds, argv[3], std::string(argv[4])=="bool");
}
