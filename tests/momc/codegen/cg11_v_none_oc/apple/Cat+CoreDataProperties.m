//
//  Cat+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Cat+CoreDataProperties.h"

@implementation Cat (CoreDataProperties)

+ (NSFetchRequest<Cat *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Cat"];
}

@dynamic n;

@end
