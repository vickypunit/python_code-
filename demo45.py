import numpy
nums=numpy.array([44,54,65,76,89,67]);
print("Origanal array is:  ",nums)
print("sum of all array :  ",numpy.sum(nums));
print(" array :  ",numpy.sum(nums));
print("avg of all items array :  ",numpy.mean(nums));
print(" max of all items array :  ",numpy.max(nums));
print(" min of all items array :  ",numpy.min(nums));
print("index of min items array :  ",numpy.argmin(nums));
print("index of max items array :  ",numpy.argmax(nums));
arr=numpy.sort(nums);
print("Sorted array is :  ",arr);
