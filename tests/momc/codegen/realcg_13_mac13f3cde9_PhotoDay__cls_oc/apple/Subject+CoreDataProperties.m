//
//  Subject+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Subject+CoreDataProperties.h"

@implementation Subject (CoreDataProperties)

+ (NSFetchRequest<Subject *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Subject"];
}

@dynamic absent;
@dynamic accessId;
@dynamic addedBy;
@dynamic createdAt;
@dynamic firstName;
@dynamic grade;
@dynamic identifier;
@dynamic jobId;
@dynamic lastName;
@dynamic period;
@dynamic sessionPhotoFileName;
@dynamic sessionPhotoUrl;
@dynamic studentId;
@dynamic teacher;
@dynamic updatedAt;
@dynamic associatedJob;
@dynamic ownerList;

@end
