// Royal gift exchange problem
using System;
using System.Collections.Generic;

class MainClass {
    public static void FindYoungestMember(int n, int m, List<Tuple<int, int>> gifts) {
        // Write your logic here.
        int[] indegree = new int[n+1];
        int[] outdegree = new int[n+1];

        foreach (var gift in gifts){
            int giver = gift.Item1;
            int receiver = gift.Item2;

            outdegree[giver]++;
            indegree[receiver]++;
        }

        bool found = false;
        for (int mem = 1; mem <= n; mem++){
            if (indegree[mem]==n-1 && outdegree[mem] == 0){
                Console.WriteLine(mem);
                found = true;
            }
        }

        if(!found){
            Console.WriteLine(-1);
        }
    }

    public static void Main (string[] args) {
        string[] input = Console.ReadLine().Split();
        int n = int.Parse(input[0]);
        int m = int.Parse(input[1]);
        List<Tuple<int, int>> gifts = new List<Tuple<int, int>>();
        for (int i = 0; i < m; i++) {
            string[] giftInput = Console.ReadLine().Split();
            int a_i = int.Parse(giftInput[0]);
            int b_i = int.Parse(giftInput[1]);
            gifts.Add(new Tuple<int, int>(a_i, b_i));
        }
        FindYoungestMember(n, m, gifts);
    }
}


