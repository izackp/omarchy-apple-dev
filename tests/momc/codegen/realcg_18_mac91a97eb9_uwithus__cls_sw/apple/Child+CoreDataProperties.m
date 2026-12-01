//
//  Child+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Child+CoreDataProperties.h"

@implementation Child (CoreDataProperties)

+ (NSFetchRequest<Child *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Child"];
}

@dynamic available;
@dynamic availableUntil;
@dynamic color;
@dynamic createdAt;
@dynamic firstName;
@dynamic fullName;
@dynamic lastAvailable;
@dynamic lastName;
@dynamic muted;
@dynamic photo;
@dynamic statusMessage;
@dynamic connectedChildrenInverse;
@dynamic family;
@dynamic friends;
@dynamic madeAvailableBy;

@end
