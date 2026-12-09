#include "project_core.hpp"
#include <chrono>
#include <iomanip>
#include <stdexcept>

using Clock=std::chrono::steady_clock;

void matrixStep(const std::vector<unsigned char>& field,
                std::vector<unsigned char>& next, int width, int height) {
    for(int y=0;y<height;++y) {
        const int prev=(y==0?height-1:y-1)*width;
        const int row=y*width;
        const int after=(y+1==height?0:y+1)*width;
        for(int x=0;x<width;++x) {
            const int left=x==0?width-1:x-1;
            const int right=x+1==width?0:x+1;
            const int count=field[prev+left]+field[prev+x]+field[prev+right]
                           +field[row+left]+field[row+right]
                           +field[after+left]+field[after+x]+field[after+right];
            next[row+x]=count==3 || (count==2 && field[row+x]);
        }
    }
}

template<class F> double measure(F&& work) {
    const auto start=Clock::now();
    work();
    return std::chrono::duration<double,std::milli>(Clock::now()-start).count();
}

int main() {
    constexpr int rounds=100;
    const std::vector<Cell> glider{{1,0},{2,1},{0,2},{1,2},{2,2}};
    std::cout<<"width,height,alive,samples,sparse_ms,matrix_ms,matrix_over_sparse\n";
    std::cout<<std::fixed<<std::setprecision(6);
    for(const auto& dimensions:std::vector<Cell>{{120,75},{480,300},{960,600},{1920,1200}}) {
        const int width=dimensions.first, height=dimensions.second;
        for(const int alive:{50,100,250,500}) {
            const int area=width*height;
            double sparseMs=0,matrixMs=0;
            std::vector<unsigned char> field(area),next(area);
            std::vector<int> occupied;
            for(int i=0;i<alive/5;++i)
                for(const auto& [x,y]:glider) {
                    const int at=(y+6*(i/20)+4)*width+x+6*(i%20);
                    field[at]=1;
                    occupied.push_back(at);
                }
            for(int trial=-10;trial<rounds;++trial) {
                Life sparse(width,height);
                for(const int at:occupied) sparse.setCell(at%width,at/width,true);
                const auto sparseStep=[&]{sparse.step();};
                const auto denseStep=[&]{matrixStep(field,next,width,height);};
                double a,b;
                if(trial%2==0) { a=measure(sparseStep); b=measure(denseStep); }
                else { b=measure(denseStep); a=measure(sparseStep); }
                int live=0;
                for(int cell=0;cell<area;++cell) {
                    if(!next[cell]) continue;
                    ++live;
                    if(!sparse.cells().count(cell)) throw std::runtime_error("Cell mismatch");
                }
                if(live!=sparse.population()) throw std::runtime_error("Population mismatch");
                if(trial>=0) { sparseMs+=a; matrixMs+=b; }
            }
            std::cout<<width<<','<<height<<','<<alive<<','<<rounds<<','<<sparseMs/rounds<<','
                     <<matrixMs/rounds<<','<<matrixMs/sparseMs<<'\n';
        }
    }
}
