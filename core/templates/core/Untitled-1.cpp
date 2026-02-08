#include <iostream>
using namespace std;
void hanoi(int n,char start,char destination,char helper){
    if(n==1){
        cout<<"Move disk from " << start << "to" << destination <<endl;
        return;
    }
    hanoi(n -1,start,destination,helper);
        cout<<"Move disk" << n << " from " << start << destination <<endl;
    hanoi(n-1,helper,start,destination);
        cout << "move disk from " << n << "from" << helper << destination << endl;
        
        

}
int main(){
    hanoi(5,'A','C','B');
}
