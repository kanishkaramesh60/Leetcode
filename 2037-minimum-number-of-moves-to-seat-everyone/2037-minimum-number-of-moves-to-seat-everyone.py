class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        seats=sorted(seats)
        students=sorted(students)
        c=0
        for i in range(len(students)):
            c+=abs(students[i]-seats[i])
        return c