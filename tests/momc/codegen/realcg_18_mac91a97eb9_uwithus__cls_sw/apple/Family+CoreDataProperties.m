//
//  Family+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Family+CoreDataProperties.h"

@implementation Family (CoreDataProperties)

+ (NSFetchRequest<Family *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Family"];
}

@dynamic createdAt;
@dynamic name;
@dynamic adults;
@dynamic children;
@dynamic connectedChildren;
@dynamic connectedFamilies;
@dynamic connectionsPendingFor;
@dynamic pendingFamilyConnections;

@end
