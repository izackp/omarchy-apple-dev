//
//  Base+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Base+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Base (CoreDataProperties)

+ (NSFetchRequest<Base *> *)fetchRequest;

@property (nullable, nonatomic, copy) NSUUID *uid;
@property (nonatomic) NSTimeInterval created;

@end

NS_ASSUME_NONNULL_END
