//
//  Base+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Base+CoreDataProperties.h"

@implementation Base (CoreDataProperties)

+ (NSFetchRequest<Base *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Base"];
}

@dynamic uid;
@dynamic created;

@end
