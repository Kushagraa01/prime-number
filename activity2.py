def sieve_of_eratosthenes(num):
    prime=[True for i in range(num+1)]
    p=2
    while(p*p<=num):
        if(prime[p]==True):
            for i in range(p*p, num+1,p):
                prime[i]=False
        p+=1
    for p in range(2,num+1):
        if prime[p]:
            print(p)

num=int(input("Enter any number:"))
print("following are the prime number smaler"),
print("than or equal to", num)
sieve_of_eratosthenes(num)