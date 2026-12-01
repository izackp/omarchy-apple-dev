//
//  P+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias PCoreDataPropertiesSet = NSSet

extension P {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<P> {
        return NSFetchRequest<P>(entityName: "P")
    }

    @NSManaged public var id: String?

}

extension P : Identifiable {

}
