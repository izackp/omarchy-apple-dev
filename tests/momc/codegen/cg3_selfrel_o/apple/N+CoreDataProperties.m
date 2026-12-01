//
//  N+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "N+CoreDataProperties.h"

@implementation N (CoreDataProperties)

+ (NSFetchRequest<N *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"N"];
}

@dynamic next;
@dynamic kids;

@end
