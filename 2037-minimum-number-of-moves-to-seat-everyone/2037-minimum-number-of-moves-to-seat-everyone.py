class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        seats.sort()
        students.sort()
        print(seats)
        print(students)
        c=0
        for i in range(len(students)):
            c+=abs(students[i]-seats[i])
        return c