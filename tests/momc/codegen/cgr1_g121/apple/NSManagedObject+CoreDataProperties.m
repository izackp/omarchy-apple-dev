//
//  NSManagedObject+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "NSManagedObject+CoreDataProperties.h"

@implementation NSManagedObject (CoreDataProperties)

+ (NSFetchRequest<NSManagedObject *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Thing"];
}

@dynamic name;
@dynamic NSThing;
@dynamic alpha;

@end
